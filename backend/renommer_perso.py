import os, sys

dossier_images = "images"
EXT = (".jpg", ".jpeg", ".png", ".webp")

categories = sys.argv[1:]
if not categories:
    print("Usage : python renommer_perso.py mode beaute maison")
    sys.exit()

for categorie in categories:
    chemin_cat = os.path.join(dossier_images, categorie)
    fichiers = sorted(f for f in os.listdir(chemin_cat)
                      if f.lower().endswith(EXT))

    # Passe 1 : noms temporaires (évite les collisions)
    temporaires = []
    for i, ancien in enumerate(fichiers, start=1):
        ext = os.path.splitext(ancien)[1].lower()
        tmp = f"tmp_{i}{ext}"
        os.rename(os.path.join(chemin_cat, ancien),
                  os.path.join(chemin_cat, tmp))
        temporaires.append(tmp)

    # Passe 2 : noms définitifs
    for i, tmp in enumerate(temporaires, start=1):
        ext = os.path.splitext(tmp)[1]
        os.rename(os.path.join(chemin_cat, tmp),
                  os.path.join(chemin_cat, f"{categorie}_{i:02d}{ext}"))

    print(categorie, ":", len(fichiers), "images renommées")