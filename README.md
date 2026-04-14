# Project 2 — AI-Powered DuckDB Anomaly Reporter

## What This Does
An automated data quality pipeline that connects to a real DuckDB database, 
runs six financial data quality checks, and uses the Claude API to generate 
a plain-English severity-ranked report for both engineers and business stakeholders.

## Why This Matters
Manual data quality checks in fintech are slow and inconsistent. This pipeline 
automates anomaly detection and uses AI to communicate findings clearly — 
reducing reporting time and catching issues before they hit production systems.

## Anomaly Checks Performed
- Completeness — percentage of fully complete records
- Null detection — identifies missing values per column
- Duplicate transactions — flags repeated transaction IDs
- High value transactions — flags amounts over $20,000 for BSA/AML review
- Invalid amounts — detects zero or negative transaction amounts
- Failed transactions — groups failures by account ID

## Tech Stack
- Python 3
- DuckDB 1.5
- Claude API (Anthropic) — AI-powered report generation
- Pandas
- Markdown

## Output
Generates a formatted HTML report with severity rankings (HIGH/MEDIUM/LOW), 
root cause analysis, and recommended remediation actions.

## How To Run

1. Clone the repository
2. Create a `.env` file with your `ANTHROPIC_API_KEY`
3. Install dependencies:
pip install duckdb pandas anthropic python-dotenv markdown

4. Create the database:
python create_db.py

5. Run the reporter:
python project2_ai_dq_reporter.py

6. Open `dq_report.html` in your browser

## Domain Context
Built with fintech transaction data including BSA/AML compliance considerations, 
settlement risk detection, and regulatory reporting awareness.

## Author
Kavya — AI-Augmented Data Quality Engineer
15 years experience in Fintech, Banking, Cybersecurity & Insurance