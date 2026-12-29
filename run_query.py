import sqlite3

db = sqlite3.connect("p2p.db")
rows = db.execute("""
    SELECT vendor_id, invoice_no, amount, COUNT(*) AS times_entered
    FROM invoices
    GROUP BY vendor_id, invoice_no, amount
    HAVING COUNT(*) > 1
""").fetchall()

print("Duplicate invoices:", len(rows))
for row in rows[:10]:
    print(row)
db.close()