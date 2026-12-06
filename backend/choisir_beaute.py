import zipfile, os
import pandas as pd

ZIP = r"C:\Users\khawl\Downloads\archive.zip"
DEST = os.path.join("images", "beaute")
TYPES = ["Perfume and Body Mist", "Lipstick", "Nail Polish",
         "Deodorant", "Moisturizer", "Face Wash and Cleanser"]
PAR_TYPE = 5

os.makedirs(DEST, exist_ok=True)

with zipfile.ZipFile(ZIP) as z:
    noms = set(z.namelist())
    with z.open("styles.csv") as f:
        df = pd.read_csv(f, on_bad_lines="skip")

    for t in TYPES:
        dispo = df[df["articleType"] == t]
        print(t, ":", len(dispo), "produits disponibles")
        if len(dispo) == 0:
            continue
        choix = dispo.sample(min(PAR_TYPE, len(dispo)), random_state=1)
        for _, ligne in choix.iterrows():
            src = f"images/{ligne['id']}.jpg"
            if src in noms:
                sortie = os.path.join(DEST, f"{t.replace(' ', '')}_{ligne['id']}.jpg")
                with open(sortie, "wb") as out:
                    out.write(z.read(src))