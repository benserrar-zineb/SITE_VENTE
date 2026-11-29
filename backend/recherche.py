# --- Bonus : 7iyed les messages dyal TensorFlow ---
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

# --- Partie 1 : Les imports, l'IA w l'ma3mel ---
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

# --- Partie 2 : 7ell les cahiers ---
vecteurs = np.load("vecteurs.npy")
chemins = np.load("chemins.npy")

# --- Partie 3 : Tswira li bghina nqlbo biha ---
image_requete = "tests/test_jouet.avif"
vecteur_requete = extraire_vecteur(image_requete)

# --- Partie 4 : Qaren ---
scores = cosine_similarity([vecteur_requete], vecteurs)[0]

# --- Partie 5 : Rtteb w werrini les 5 lawlin ---
ordre = np.argsort(scores)[::-1]

for i in ordre[:5]:
    print(chemins[i], "→ score :", round(float(scores[i]), 3))