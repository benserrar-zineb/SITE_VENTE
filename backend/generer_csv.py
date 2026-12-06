import os, csv

DOSSIER = "images"
FICHIER = "produits.csv"
COLONNES = ["id", "nom", "categorie", "marque", "prix", "chemin_image"]

lignes = []
if os.path.exists(FICHIER):
    with open(FICHIER, encoding="utf-8", newline="") as f:
        lignes = list(csv.DictReader(f))

deja = {l["chemin_image"] for l in lignes}
prochain_id = max([int(l["id"]) for l in lignes], default=0) + 1

for cat in sorted(os.listdir(DOSSIER)):
    dossier_cat = os.path.join(DOSSIER, cat)
    if not os.path.isdir(dossier_cat):
        continue
    for nom_fichier in sorted(os.listdir(dossier_cat)):
        if not nom_fichier.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            continue
        chemin = f"images/{cat}/{nom_fichier}"
        if chemin in deja:
            continue
        lignes.append({"id": prochain_id, "nom": "", "categorie": cat,
                       "marque": "", "prix": "", "chemin_image": chemin})
        prochain_id += 1

with open(FICHIER, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLONNES)
    w.writeheader()
    w.writerows(lignes)

print(f"{len(lignes)} produits dans {FICHIER}. Complète nom, marque et prix.")