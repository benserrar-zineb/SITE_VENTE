import os

dossier_images = "images"

for categorie in os.listdir(dossier_images):
    chemin_categorie = os.path.join(dossier_images, categorie)
    fichiers = sorted(os.listdir(chemin_categorie))

    for i, ancien_nom in enumerate(fichiers, start=1):
        extension = os.path.splitext(ancien_nom)[1].lower()
        nouveau_nom = f"{categorie}_{i:02d}{extension}"
        os.rename(os.path.join(chemin_categorie, ancien_nom),
                  os.path.join(chemin_categorie, nouveau_nom))

    print(categorie, ":", len(fichiers), "images renommées")