import csv, re

FICHIER = "produits.csv"
COLONNES = ["id", "nom", "categorie", "marque", "prix", "chemin_image"]

# (nom du type, prix de base en MAD), par groupes dans l'ordre des fichiers
GROUPES = {
    "mode": (5, [("Chaussures casual", 350), ("Sac à main", 280), ("Jean", 250),
                 ("Lunettes de soleil", 150), ("Haut", 120), ("T-shirt", 90)]),
    "beaute": (5, [("Déodorant", 35), ("Nettoyant visage", 60),
                   ("Rouge à lèvres", 70), ("Vernis à ongles", 40), ("Parfum", 250)]),
    "maison": (7, [("Armoire", 1500), ("Chaise", 300),
                   ("Réfrigérateur", 3500), ("Table", 900)]),
}
GENERIQUE = {"jouets": ("Jouet", 120), "sport": ("Article de sport", 200),
             "montres": ("Montre", 450)}

with open(FICHIER, encoding="utf-8", newline="") as f:
    lignes = list(csv.DictReader(f))

for l in lignes:
    cat = l["categorie"]
    n = int(re.search(r"_(\d+)\.", l["chemin_image"]).group(1))
    if cat in GROUPES:
        taille, types = GROUPES[cat]
        i = min((n - 1) // taille, len(types) - 1)
        k = (n - 1) % taille + 1
        label, base = types[i]
    else:
        label, base = GENERIQUE.get(cat, (cat.capitalize(), 100))
        k = n
    l["nom"] = f"{label} {k}"
    l["marque"] = "Sans marque"
    l["prix"] = base + (k % 5) * 10

with open(FICHIER, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=COLONNES)
    w.writeheader()
    w.writerows(lignes)

print(len(lignes), "produits remplis.")