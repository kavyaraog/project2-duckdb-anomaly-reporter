import duckdb

# Connect to DuckDB - this creates a file called transactions.db
conn = duckdb.connect("transactions.db")

# Create transactions table with realistic fintech data
conn.execute("""
    CREATE OR REPLACE TABLE transactions AS
    SELECT * FROM (
        VALUES
        (1,  'TXN001', 250.00,   'success', 'Walmart',  '2024-01-01', 'ACC001'),
        (2,  'TXN002', 15200.00, 'failed',  'Amazon',   '2024-01-02', 'ACC002'),
        (3,  'TXN003', NULL,     'success', 'Target',   '2024-01-02', 'ACC003'),
        (4,  'TXN004', 9800.00,  'success', 'Walmart',  '2024-01-03', 'ACC001'),
        (5,  'TXN005', 11000.00, 'failed',  'BestBuy',  '2024-01-03', 'ACC004'),
        (6,  'TXN006', 430.00,   'success', 'Amazon',   '2024-01-04', 'ACC002'),
        (7,  'TXN007', NULL,     'failed',  'Target',   '2024-01-04', 'ACC005'),
        (8,  'TXN008', 5600.00,  'success', NULL,       '2024-01-05', 'ACC003'),
        (9,  'TXN009', 22000.00, 'success', 'Walmart',  '2024-01-05', 'ACC001'),
        (10, 'TXN010', 310.00,   NULL,      'BestBuy',  '2024-01-06', 'ACC006'),
        (11, 'TXN002', 15200.00, 'failed',  'Amazon',   '2024-01-02', 'ACC002'),
        (12, 'TXN011', -50.00,   'success', 'Target',   '2024-01-06', 'ACC007'),
        (13, 'TXN012', 8900.00,  'success', 'Walmart',  '2024-01-07', 'ACC001'),
        (14, 'TXN013', 25000.00, 'success', 'Amazon',   '2024-01-07', 'ACC008'),
        (15, 'TXN014', 175.00,   'success', 'BestBuy',  '2024-01-08', 'ACC009')
    ) t(id, transaction_id, amount, status, merchant, date, account_id)
""")

print("✅ Database created successfully!")
print(f"✅ Total records: {conn.execute('SELECT COUNT(*) FROM transactions').fetchone()[0]}")
print(f"✅ Saved to: transactions.db")

conn.close()
