# ===== Partie 1 : Les imports =====
import os
import sqlite3
import random
from flask import Flask, request, jsonify, send_from_directory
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
SEUIL = 0.45

# ===== Partie 4 : Fonction li katchouf l'extension =====
def extension_autorisee(nom_fichier):
    if "." not in nom_fichier:
        return False
    extension = nom_fichier.rsplit(".", 1)[1].lower()
    return extension in EXTENSIONS_AUTORISEES

# ===== Partie 5 : Connexion l la base de donnees (Khawla) =====
def get_db():
    conn = sqlite3.connect("catalogue.db")
    conn.row_factory = sqlite3.Row
    return conn

# ===== Partie 6 : Route l'page l'awla =====
@app.route("/")
def accueil():
    return "Salam! Serveur khddam."

# ===== Partie 7 : Route dyal la recherche par image =====
@app.route("/recherche", methods=["POST"])
def recherche():
    if "image" not in request.files:
        return jsonify({"erreur": "Aucune image envoyée."}), 400

    fichier = request.files["image"]

    if fichier.filename == "":
        return jsonify({"erreur": "Aucune image sélectionnée."}), 400

    if not extension_autorisee(fichier.filename):
        return jsonify({"erreur": "Format non accepté. Utilisez JPG, PNG, WEBP ou AVIF."}), 400

    chemin = os.path.join(DOSSIER_UPLOADS, fichier.filename)
    fichier.save(chemin)

    try:
        with Image.open(chemin) as img:
            img.verify()
    except Exception:
        os.remove(chemin)
        return jsonify({"erreur": "Le fichier n'est pas une image valide."}), 400

    resultats = rechercher(chemin)

    conn = get_db()
    produits_trouves = []
    for chemin_image, score in resultats:
        if score >= SEUIL:
            chemin_web = chemin_image.replace("\\", "/")
            ligne = conn.execute(
                "SELECT * FROM products WHERE chemin_image = ?", (chemin_web,)).fetchone()
            if ligne is not None:
                produit = dict(ligne)
                produit["score"] = score
                produits_trouves.append(produit)
    conn.close()

    if len(produits_trouves) == 0:
        return jsonify({"message": "Aucun produit similaire trouvé.", "resultats": []})

    return jsonify({"message": "", "resultats": produits_trouves})

# ===== Partie 8 : Route dyal la recherche textuelle (JDIDA) =====
@app.route("/recherche/texte")
def recherche_texte():
    mot = request.args.get("q", "").strip()

    if mot == "":
        return jsonify({"erreur": "Veuillez saisir un mot-clé."}), 400

    conn = get_db()
    motif = "%" + mot + "%"
    lignes = conn.execute(
        "SELECT * FROM products WHERE nom LIKE ? OR categorie LIKE ? OR marque LIKE ?",
        (motif, motif, motif)).fetchall()
    conn.close()

    produits = [dict(l) for l in lignes]

    if len(produits) == 0:
        return jsonify({"message": "Aucun produit ne correspond à « " + mot + " ».", "resultats": []})

    return jsonify({"message": "", "resultats": produits})

# ===== Partie 9 : Route bach nwerriw tsawer dyal l'catalogue =====
@app.route("/images/<path:nom_fichier>")
def servir_image(nom_fichier):
    return send_from_directory("images", nom_fichier)

# ===== Partie 10 : Produits aleatoires (Khawla) =====
@app.route("/produits/aleatoires")
def produits_aleatoires():
    conn = get_db()
    lignes = conn.execute(
        "SELECT * FROM products ORDER BY RANDOM() LIMIT 12").fetchall()
    conn.close()
    return jsonify([dict(l) for l in lignes])

# ===== Partie 11 : Fiche produit (Khawla) =====
@app.route("/produit/<int:id_produit>")
def fiche_produit(id_produit):
    conn = get_db()
    ligne = conn.execute(
        "SELECT * FROM products WHERE id = ?", (id_produit,)).fetchone()
    conn.close()
    if ligne is None:
        return jsonify({"erreur": "Produit introuvable."}), 404
    return jsonify(dict(ligne))

# ===== Partie 12 : Ila tswira kbira bzaf =====
@app.errorhandler(413)
def fichier_trop_grand(e):
    return jsonify({"erreur": "Image trop grande (maximum 5 Mo)."}), 413

# ===== Partie 13 : Chghel l'serveur =====
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)