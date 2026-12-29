import csv, sqlite3, pathlib
root = pathlib.Path(__file__).resolve().parents[1]
rows = list(csv.reader(open(root / "data/orders.csv")))
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE orders (" + ",".join(rows[0]) + ")")
db.executemany("INSERT INTO orders VALUES (" + ",".join("?" * len(rows[0])) + ")",
               [[None if v == "" else (float(v) if v.lstrip("-").replace(".", "", 1).isdigit() else v) for v in r] for r in rows[1:]])
out = root / "output"; out.mkdir(exist_ok=True)
summary = []
for block in (root / "sql/checks.sql").read_text().split("-- check:")[1:]:
    name, query = block.split("\n", 1)
    cur = db.execute(query); found = cur.fetchall()
    with open(out / (name.strip() + ".csv"), "w", newline="") as f:
        c = csv.writer(f); c.writerow([d[0] for d in cur.description]); c.writerows(found)
    summary.append((name.strip(), len(found)))
with open(out / "summary.csv", "w", newline="") as f:
    c = csv.writer(f); c.writerow(["check", "rows_flagged"]); c.writerows(summary)
print(len(rows) - 1, "rows checked", summary)
