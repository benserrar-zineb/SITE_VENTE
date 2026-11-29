# ===== Partie 1 : Les imports =====
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
from moteur import rechercher

# ===== Partie 2 : Sawb l'serveur =====
app = Flask(__name__)
CORS(app)

# ===== Partie 3 : Les reglages =====
DOSSIER_UPLOADS = "uploads"
os.makedirs(DOSSIER_UPLOADS, exist_ok=True)
EXTENSIONS_AUTORISEES = {"jpg", "jpeg", "png", "webp", "avif"}
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
SEUIL = 0.45   # <-- JDID : l'7ad dyal l'score

# ===== Partie 4 : Fonction li katchouf l'extension =====
def extension_autorisee(nom_fichier):
    if "." not in nom_fichier:
        return False
    extension = nom_fichier.rsplit(".", 1)[1].lower()
    return extension in EXTENSIONS_AUTORISEES

# ===== Partie 5 : Route l'page l'awla =====
@app.route("/")
def accueil():
    return "Salam! Serveur khddam."

# ===== Partie 6 : Route dyal la recherche =====
@app.route("/recherche", methods=["POST"])
def recherche():
    # Etape 1 : Wach kayn fichier?
    if "image" not in request.files:
        return jsonify({"erreur": "Aucune image envoyée."}), 400

    fichier = request.files["image"]

    # Etape 2 : Wach 3ndo smiya?
    if fichier.filename == "":
        return jsonify({"erreur": "Aucune image sélectionnée."}), 400

    # Etape 3 : Wach l'format mzyan?
    if not extension_autorisee(fichier.filename):
        return jsonify({"erreur": "Format non accepté. Utilisez JPG, PNG, WEBP ou AVIF."}), 400

    # Etape 4 : Khzen w chouf wach tswira l7a9i9iya
    chemin = os.path.join(DOSSIER_UPLOADS, fichier.filename)
    fichier.save(chemin)

    try:
        with Image.open(chemin) as img:
            img.verify()
    except Exception:
        os.remove(chemin)
        return jsonify({"erreur": "Le fichier n'est pas une image valide."}), 400

    # Etape 5 : 9leb b l'IA
    resultats = rechercher(chemin)

    # Etape 6 (JDID) : Khalli ghir li dowz l'seuil
    resultats_pertinents = []
    for chemin_image, score in resultats:
        if score >= SEUIL:
            resultats_pertinents.append([chemin_image, score])

    if len(resultats_pertinents) == 0:
        return jsonify({"message": "Aucun produit similaire trouvé.", "resultats": []})

    return jsonify({"message": "", "resultats": resultats_pertinents})

# ===== Partie 7 : Ila tswira kbira bzaf =====
@app.errorhandler(413)
def fichier_trop_grand(e):
    return jsonify({"erreur": "Image trop grande (maximum 5 Mo)."}), 413

# ===== Partie 8 : Chghel l'serveur =====
if __name__ == "__main__":
    app.run(debug=True, port=5000)