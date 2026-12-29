"""Creates SIMULATED procure-to-pay data and loads it into p2p.db (SQLite)."""
import csv, random, sqlite3
from datetime import date, timedelta

random.seed(42)
vendors = [f"V{i:03d}" for i in range(1, 41)]
depts = ["IT", "HR", "Operations", "Marketing", "Finance"]
pos, invoices, payments = [], [], []

def add_days(d, n):
    return d + timedelta(days=n)

for i in range(1, 5001):
    po_id, vendor, dept = f"PO{i:05d}", random.choice(vendors), random.choice(depts)
    amount = round(random.uniform(5000, 200000), 2)
    created = add_days(date(2025, 1, 1), random.randint(0, 364))
    wait = random.randint(4, 15) if dept == "Operations" else random.randint(1, 5)
    approved = add_days(created, wait)
    pos.append((po_id, vendor, dept, amount, created.isoformat(), approved.isoformat()))

    inv_amount = amount
    if random.random() < 0.04:            # amount mismatch
        inv_amount = round(amount * random.uniform(1.03, 1.20), 2)
    inv_date = add_days(approved, random.randint(3, 20))
    due = add_days(inv_date, 30)
    inv_no = f"{vendor}-{i:05d}"
    copies = 2 if random.random() < 0.02 else 1   # duplicate entry
    for _ in range(copies):
        inv_id = f"INV{len(invoices) + 1:05d}"
        invoices.append((inv_id, po_id, vendor, inv_no, inv_amount,
                         inv_date.isoformat(), due.isoformat()))
        late = random.random() < (0.35 if wait > 7 else 0.10)
        offset = random.randint(1, 25) if late else -random.randint(0, 10)
        payments.append((f"PAY{len(payments) + 1:05d}", inv_id, inv_amount,
                         add_days(due, offset).isoformat()))

tables = {
    "purchase_orders": (["po_id", "vendor_id", "department", "amount", "created_date", "approved_date"], pos),
    "invoices": (["invoice_id", "po_id", "vendor_id", "invoice_no", "amount", "invoice_date", "due_date"], invoices),
    "payments": (["payment_id", "invoice_id", "amount", "paid_date"], payments),
}

db = sqlite3.connect("p2p.db")
for name, (cols, rows) in tables.items():
    with open(f"{name}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        w.writerows(rows)
    types = ", ".join(f"{c} {'REAL' if c == 'amount' else 'TEXT'}" for c in cols)
    db.execute(f"DROP TABLE IF EXISTS {name}")
    db.execute(f"CREATE TABLE {name} ({types})")
    db.executemany(f"INSERT INTO {name} VALUES ({','.join('?' * len(cols))})", rows)
    print(name, len(rows))
db.commit()
db.close()
