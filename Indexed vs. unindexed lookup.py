import sqlite3, time, os

if os.path.exists("campus.db"):
    os.remove("campus.db")
db = sqlite3.connect("campus.db")
db.execute("CREATE TABLE student (nim INTEGER, name TEXT, gpa REAL)")
rows = ((2702000000 + i, "student%07d" % i, (i * 37 % 400) / 100)
        for i in range(1_000_000))
db.executemany("INSERT INTO student VALUES (?,?,?)", rows)
db.commit()

QUERY = "SELECT name FROM student WHERE nim = 2702999999"  # last row inserted

def lookup(label):
    plan = db.execute("EXPLAIN QUERY PLAN " + QUERY).fetchall()[0][3]
    t = time.perf_counter()
    for _ in range(20):                      # average of 20 lookups
        row = db.execute(QUERY).fetchone()
    ms = (time.perf_counter() - t) / 20 * 1000
    print(f"{label}\n  plan: {plan}\n  time: {ms:.3f} ms -> {row[0]}")

lookup("no index")
db.execute("CREATE INDEX idx_nim ON student(nim)")
lookup("with index")
print("rows: 1000000, SQLite", sqlite3.sqlite_version)