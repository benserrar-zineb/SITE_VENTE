# --- Partie 1 : L'IA w l'ma3mel ---
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

import numpy as np
from PIL import Image
from sklearn.metrics.pairwise import cosine_similarity
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

model = MobileNetV2(weights="imagenet", include_top=False,
                    pooling="avg", input_shape=(224, 224, 3))

def extraire_vecteur(chemin_image):
    image = Image.open(chemin_image).convert("RGB")
    image = image.resize((224, 224))
    tableau = np.array(image, dtype="float32")
    tableau = np.expand_dims(tableau, axis=0)
    tableau = preprocess_input(tableau)
    vecteur = model.predict(tableau, verbose=0)[0]
    return vecteur

vecteurs = np.load("vecteurs.npy")
chemins = np.load("chemins.npy")

# --- Partie 2 : La fonction rechercher ---
def rechercher(image_requete, k=5):
    vecteur_requete = extraire_vecteur(image_requete)
    scores = cosine_similarity([vecteur_requete], vecteurs)[0]
    ordre = np.argsort(scores)[::-1]
    resultats = []
    for i in ordre[:k]:
        resultats.append((str(chemins[i]), float(scores[i])))
    return resultats

# --- Partie 3 : Test (ghir ila lanciti moteur.py direct) ---
if __name__ == "__main__":
    for chemin, score in rechercher("tests/test_jouet.avif"):
        print(chemin, "→ score :", round(score, 3))