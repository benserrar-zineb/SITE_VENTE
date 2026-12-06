import zipfile, io, os
import pandas as pd

ZIP = r"C:\Users\khawl\Downloads\archive.zip"
DEST = os.path.join("images", "mode")
TYPES = ["Tshirts", "Casual Shoes", "Handbags", "Tops",
         "Sunglasses", "Jeans"]
PAR_TYPE = 5

os.makedirs(DEST, exist_ok=True)

with zipfile.ZipFile(ZIP) as z:
    noms = set(z.namelist())
    with z.open("styles.csv") as f:
        df = pd.read_csv(f, on_bad_lines="skip")

    for t in TYPES:
        choix = df[df["articleType"] == t].sample(PAR_TYPE, random_state=1)
        for _, ligne in choix.iterrows():
            src = f"images/{ligne['id']}.jpg"
            if src in noms:
                sortie = os.path.join(DEST, f"{t.replace(' ', '')}_{ligne['id']}.jpg")
                with open(sortie, "wb") as out:
                    out.write(z.read(src))
        print(t, ": ok")