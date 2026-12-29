"""Runs each query in queries.sql, prints a preview and saves results to results/."""
import csv, os, sqlite3

os.makedirs("results", exist_ok=True)
db = sqlite3.connect("p2p.db")
for block in open("queries.sql").read().split("-- name: ")[1:]:
    name, sql = block.split("\n", 1)
    cur = db.execute(sql)
    cols = [c[0] for c in cur.description]
    rows = cur.fetchall()
    with open(f"results/{name}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        w.writerows(rows)
    print(f"\n{name}: {len(rows)} rows")
    print(cols)
    for row in rows[:5]:
        print(row)
db.close()
