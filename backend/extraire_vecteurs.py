import os
import numpy as np
from PIL import Image
from tensorflow.keras.applications import MobileNetV2
from tensorflow.keras.applications.mobilenet_v2 import preprocess_input

# 1. Charger le modèle déjà entraîné, sans la dernière couche
model = MobileNetV2(weights="imagenet", include_top=False,
                    pooling="avg", input_shape=(224, 224, 3))

# 2. Fonction qui transforme une image en vecteur
def extraire_vecteur(chemin_image):
    image = Image.open(chemin_image).convert("RGB")
    image = image.resize((224, 224))
    tableau = np.array(image, dtype="float32")
    tableau = np.expand_dims(tableau, axis=0)
    tableau = preprocess_input(tableau)
    vecteur = model.predict(tableau, verbose=0)[0]
    return vecteur

# 3. Parcourir toutes les images du catalogue
vecteurs = []
chemins = []

for categorie in os.listdir("images"):
    dossier = os.path.join("images", categorie)
    for nom in os.listdir(dossier):
        chemin = os.path.join(dossier, nom)
        vecteurs.append(extraire_vecteur(chemin))
        chemins.append(chemin)
        print("OK :", chemin)

# 4. Enregistrer les résultats
np.save("vecteurs.npy", np.array(vecteurs))
np.save("chemins.npy", np.array(chemins))
print("Terminé :", len(vecteurs), "images analysées")