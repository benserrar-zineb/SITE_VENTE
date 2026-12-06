import csv, sqlite3

conn = sqlite3.connect("catalogue.db")
cur = conn.cursor()
cur.execute("DROP TABLE IF EXISTS products")
cur.execute("""
    CREATE TABLE products (
        id           INTEGER PRIMARY KEY,
        nom          TEXT NOT NULL,
        categorie    TEXT NOT NULL,
        marque       TEXT,
        prix         REAL NOT NULL,
        chemin_image TEXT NOT NULL UNIQUE
    )
""")

with open("produits.csv", encoding="utf-8", newline="") as f:
    for l in csv.DictReader(f):
        cur.execute(
            "INSERT INTO products VALUES (?, ?, ?, ?, ?, ?)",
            (int(l["id"]), l["nom"], l["categorie"], l["marque"],
             float(l["prix"]), l["chemin_image"]),
        )

conn.commit()
print("Produits en base :", cur.execute("SELECT COUNT(*) FROM products").fetchone()[0])
conn.close()