import zipfile, os, random

ZIP = r"C:\Users\khawl\Downloads\archive (1).zip"
DEST = os.path.join("images", "maison")
PAR_CLASSE = 7

os.makedirs(DEST, exist_ok=True)
random.seed(1)

with zipfile.ZipFile(ZIP) as z:
    noms = [n for n in z.namelist() if n.lower().endswith((".jpg", ".jpeg", ".png"))]

    # Regroupe les images par dossier (= classe)
    classes = {}
    for n in noms:
        dossier = n.split("/")[0]
        classes.setdefault(dossier, []).append(n)

    print("Dossiers trouvés :", {k: len(v) for k, v in classes.items()})

    # TV exclue : on garde le mobilier et l'électroménager de maison
    for dossier, fichiers in sorted(classes.items()):
        if "tv" in dossier.lower() or "television" in dossier.lower():
            print(dossier, ": ignoré")
            continue
        choix = random.sample(fichiers, min(PAR_CLASSE, len(fichiers)))
        nom_classe = dossier.replace("_dataset", "")
        for src in choix:
            sortie = os.path.join(DEST, f"{nom_classe}_{os.path.basename(src)}")
            with open(sortie, "wb") as out:
                out.write(z.read(src))
        print(dossier, ": ok")