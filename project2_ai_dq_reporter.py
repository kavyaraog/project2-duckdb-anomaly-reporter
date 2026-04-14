# Project 2 - AI Assisted Data Quality Reporter with DuckDB
# New concepts learned vs Project 1:
# - Connecting to a real database file instead of hardcoded data
# - Running SQL queries directly against DuckDB
# - Fetching results into pandas DataFrames
# - Reading from a persistent data source

from dotenv import load_dotenv
load_dotenv()

import duckdb
import pandas as pd
import json
import anthropic
import markdown

# --- Connect to DuckDB database file ---
conn = duckdb.connect("transactions.db")

# Load the transactions table into a DataFrame
df = conn.execute("SELECT * FROM transactions").df()

print("✅ Connected to transactions.db")
print(f"✅ Loaded {len(df)} records")
print(df.head())


# --- Step 1: Run DQ checks ---
def run_dq_checks(df):
    findings = {}

    # Completeness
    total = len(df)
    complete = df.dropna().shape[0]
    findings["completeness_pct"] = round((complete / total) * 100, 1)
    findings["incomplete_records"] = total - complete

    # Null counts per column
    nulls = df.isnull().sum()
    nulls = nulls[nulls > 0]
    findings["null_counts"] = nulls.to_dict()

    # High value transactions (over $20,000)
    high_value = df[df["amount"] > 20000]
    findings["high_value_count"] = len(high_value)
    findings["high_value_transactions"] = high_value[["transaction_id", "amount", "merchant"]].to_dict(orient="records")

    # Duplicates based on transaction_id
    dupes = df[df.duplicated(subset=["transaction_id"])]
    findings["duplicate_count"] = len(dupes)
    findings["duplicate_transaction_ids"] = dupes["transaction_id"].tolist()

    # Invalid amounts (zero or negative)
    invalid = df[df["amount"] <= 0]
    findings["invalid_amount_count"] = len(invalid)
    findings["invalid_amounts"] = invalid[["transaction_id", "amount"]].to_dict(orient="records")

    # Failed transactions by account
    failed = df[df["status"] == "failed"]
    findings["failed_transaction_count"] = len(failed)
    findings["failed_by_account"] = failed.groupby("account_id").size().to_dict()

    return findings


# --- Step 2: Send to Claude and get report ---
def generate_ai_report(findings):
    findings_str = json.dumps(findings, indent=2)

    prompt = f"""You are a senior data quality engineer reviewing a fintech transaction dataset.

Here are the data quality findings from an automated pipeline check:

{findings_str}

Write a plain-English data quality report that includes:
1. An executive summary (2-3 sentences on overall data health)
2. Issues found - for each issue: severity (HIGH / MEDIUM / LOW), what it means, and likely cause
3. Recommended actions the data engineering team should take

Be specific, concise, and use fintech domain language. This report will be read by both engineers and business stakeholders."""

    client = anthropic.Anthropic()

    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return message.content[0].text


# --- Step 3: Run everything and save report ---
findings = run_dq_checks(df)

print("\n" + "=" * 40)
print("FINDINGS BEING SENT TO CLAUDE:")
print("=" * 40)
print(json.dumps(findings, indent=2))

print("\n" + "=" * 40)
print("GENERATING AI REPORT...")
print("=" * 40)
ai_report = generate_ai_report(findings)

print(ai_report)

# Save to HTML
with open("dq_report.html", "w", encoding="utf-8") as f:
    f.write("""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>DQ Report - Project 2</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 900px; margin: 40px auto; padding: 0 20px; }
        table { border-collapse: collapse; width: 100%; margin: 10px 0; }
        th, td { border: 1px solid #ddd; padding: 10px; text-align: left; }
        th { background-color: #f2f2f2; }
        h1, h2, h3 { color: #2c3e50; }
        code { background: #f4f4f4; padding: 2px 6px; border-radius: 3px; }
    </style>
</head>
<body>
""")
    f.write(markdown.markdown(ai_report, extensions=["tables"]))
    f.write("\n</body></html>")

print("\n✅ Report saved to dq_report.html")

conn.close()
