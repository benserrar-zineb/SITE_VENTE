import { useState, useEffect } from "react"
import "./App.css"

const API = "http://" + window.location.hostname + ":5000"

function classeScore(score) {
  if (score >= 0.7) return "badge badge-haut"
  if (score >= 0.5) return "badge badge-moyen"
  return "badge badge-bas"
}

function App() {
  const [image, setImage] = useState(null)
  const [apercu, setApercu] = useState(null)
  const [texte, setTexte] = useState("")
  const [resultats, setResultats] = useState([])
  const [message, setMessage] = useState("")
  const [chargement, setChargement] = useState(false)
  const [erreur, setErreur] = useState("")
  const [suggestions, setSuggestions] = useState([])
  const [produitChoisi, setProduitChoisi] = useState(null)
  const [survol, setSurvol] = useState(false)
  const [categories, setCategories] = useState([])
  const [filtreCategorie, setFiltreCategorie] = useState("")
  const [prixMax, setPrixMax] = useState("")
  const [tri, setTri] = useState("pertinence")

  useEffect(() => {
    fetch(API + "/produits/aleatoires")
      .then((reponse) => reponse.json())
      .then((donnees) => setSuggestions(donnees))
      .catch(() => setErreur("Impossible de charger les produits."))

    fetch(API + "/categories")
      .then((reponse) => reponse.json())
      .then((donnees) => setCategories(donnees))
      .catch(() => {})
  }, [])

  function utiliserFichier(fichier) {
    if (!fichier) return
    if (!fichier.type.startsWith("image/")) {
      setErreur("Veuillez choisir une image.")
      return
    }
    setErreur("")
    setImage(fichier)
    setApercu(URL.createObjectURL(fichier))
  }

  function choisirImage(event) {
    utiliserFichier(event.target.files[0])
  }

  function deposerImage(event) {
    event.preventDefault()
    setSurvol(false)
    utiliserFichier(event.dataTransfer.files[0])
  }

  function annulerImage() {
    setImage(null)
    setApercu(null)
    setResultats([])
    setMessage("")
    setErreur("")
    const champImage = document.getElementById("champ-image")
    const champCamera = document.getElementById("champ-camera")
    if (champImage) champImage.value = ""
    if (champCamera) champCamera.value = ""
  }

  function effacerTexte() {
    setTexte("")
    setResultats([])
    setMessage("")
    setErreur("")
  }

  function retourSuggestions() {
    setResultats([])
    setMessage("")
    setErreur("")
  }

  function reinitialiserFiltres() {
    setFiltreCategorie("")
    setPrixMax("")
    setTri("pertinence")
  }

  async function lancerRecherche() {
    setChargement(true)
    setErreur("")
    setMessage("")
    setResultats([])

    const formData = new FormData()
    formData.append("image", image)
    if (texte.trim()) {
      formData.append("texte", texte.trim())
    }

    try {
      const reponse = await fetch(API + "/recherche", {
        method: "POST",
        body: formData,
      })
      const donnees = await reponse.json()
      if (!reponse.ok) {
        setErreur(donnees.erreur)
      } else {
        setResultats(donnees.resultats)
        setMessage(donnees.message)
      }
    } catch (e) {
      setErreur("Impossible de contacter le serveur.")
    }

    setChargement(false)
  }

  async function lancerRechercheTexte() {
    if (!texte.trim()) return
    setChargement(true)
    setErreur("")
    setMessage("")
    setResultats([])

    try {
      const reponse = await fetch(API + "/recherche/texte?q=" + encodeURIComponent(texte.trim()))
      const donnees = await reponse.json()
      if (!reponse.ok) {
        setErreur(donnees.erreur)
      } else {
        setResultats(donnees.resultats)
        setMessage(donnees.message)
      }
    } catch (e) {
      setErreur("Impossible de contacter le serveur.")
    }

    setChargement(false)
  }

  async function ouvrirProduit(id) {
    try {
      const reponse = await fetch(API + "/produit/" + id)
      const donnees = await reponse.json()
      if (reponse.ok) {
        setProduitChoisi(donnees)
        window.scrollTo(0, 0)
      } else {
        setErreur(donnees.erreur)
      }
    } catch (e) {
      setErreur("Impossible de contacter le serveur.")
    }
  }

  function appliquerFiltres(liste) {
    let filtree = liste.filter((produit) => {
      if (filtreCategorie && produit.categorie !== filtreCategorie) return false
      if (prixMax !== "" && produit.prix > Number(prixMax)) return false
      return true
    })
    if (tri === "prix-asc") filtree = [...filtree].sort((a, b) => a.prix - b.prix)
    if (tri === "prix-desc") filtree = [...filtree].sort((a, b) => b.prix - a.prix)
    return filtree
  }

  function afficherCarte(produit) {
    return (
      <div className="carte" key={produit.id} onClick={() => ouvrirProduit(produit.id)}>
        <div className="carte-image">
          <img src={API + "/" + produit.chemin_image} alt={produit.nom} />
          {produit.score !== undefined && (
            <span className={classeScore(produit.score)}>
              {Math.round(produit.score * 100)} %
            </span>
          )}
        </div>
        <div className="carte-infos">
          <p className="nom">{produit.nom}</p>
          <p className="categorie">{produit.categorie}</p>
          <p className="prix">{produit.prix} DH</p>
        </div>
      </div>
    )
  }

  let contenu

  if (produitChoisi) {
    contenu = (
      <>
        <button className="bouton" onClick={() => setProduitChoisi(null)}>
          ← Retour
        </button>

        <div className="fiche">
          <img src={API + "/" + produitChoisi.chemin_image} alt={produitChoisi.nom} />
          <div className="fiche-infos">
            <h2>{produitChoisi.nom}</h2>
            <p><strong>Marque :</strong> {produitChoisi.marque}</p>
            <p><strong>Catégorie :</strong> {produitChoisi.categorie}</p>
            <p className="prix prix-grand">{produitChoisi.prix} DH</p>
          </div>
        </div>
      </>
    )
  } else {
    const enRecherche = resultats.length > 0
    const listeAffichee = appliquerFiltres(enRecherche ? resultats : suggestions)

    contenu = (
      <>
        <div className="intro">
          <h1>Trouvez un produit à partir d'une photo</h1>
          <p className="sous-titre">
            Écrivez un mot-clé, choisissez une image, ou combinez les deux.
          </p>
        </div>

        <div className="zone-recherche">
          <div className="bloc">
            <p className="bloc-titre">🔍 Recherche par mot-clé</p>
            <div className="ligne-texte">
              <input
                className="champ-texte"
                type="text"
                placeholder="Nom, marque ou catégorie..."
                value={texte}
                onChange={(event) => setTexte(event.target.value)}
                onKeyDown={(event) => { if (event.key === "Enter") lancerRechercheTexte() }}
              />
              {texte && (
                <button className="bouton bouton-gris" onClick={effacerTexte} title="Effacer">
                  ✕
                </button>
              )}
              <button className="bouton" onClick={lancerRechercheTexte} disabled={!texte.trim() || chargement}>
                Chercher
              </button>
            </div>
          </div>

          <div className="separateur">
            <span>ou</span>
          </div>

          <div className="bloc">
            <p className="bloc-titre">🖼️ Recherche par image</p>

            <label
              className={survol ? "zone-depot survol" : "zone-depot"}
              htmlFor="champ-image"
              onDragOver={(event) => { event.preventDefault(); setSurvol(true) }}
              onDragLeave={() => setSurvol(false)}
              onDrop={deposerImage}
            >
              {apercu ? (
                <img className="apercu" src={apercu} alt="Aperçu" />
              ) : (
                <>
                  <span className="icone">📷</span>
                  <span>Glissez une photo ici ou <strong>cliquez pour choisir</strong></span>
                  <span className="petit">JPG, PNG, WEBP · 5 Mo maximum</span>
                </>
              )}
            </label>

            <input id="champ-image" className="cache" type="file" accept="image/*" onChange={choisirImage} />
            <input id="champ-camera" className="cache" type="file" accept="image/*" capture="environment" onChange={choisirImage} />

            {image && texte.trim() && (
              <p className="petit">
                La recherche par image sera limitée aux produits contenant « {texte.trim()} ».
              </p>
            )}

            <div className="boutons">
              <label className="bouton bouton-secondaire" htmlFor="champ-camera">
                📸 Prendre une photo
              </label>

              <button className="bouton" onClick={lancerRecherche} disabled={!image || chargement}>
                {image && texte.trim() ? "Rechercher (image + texte)" : "Rechercher par image"}
              </button>

              {image && (
                <button className="bouton bouton-annuler" onClick={annulerImage}>
                  Annuler
                </button>
              )}
            </div>
          </div>

          {chargement && (
            <div className="chargement">
              <div className="spinner"></div>
              <p>Recherche en cours...</p>
            </div>
          )}
          {erreur && <p className="erreur">{erreur}</p>}
          {message && <p className="message">{message}</p>}
        </div>

        <div className="titre-liste">
          <h2>{enRecherche ? "Résultats" : "Produits suggérés"}</h2>
          {enRecherche && (
            <button className="lien" onClick={retourSuggestions}>
              Voir les suggestions
            </button>
          )}
        </div>

        <div className="filtres">
          <select value={filtreCategorie} onChange={(event) => setFiltreCategorie(event.target.value)}>
            <option value="">Toutes les catégories</option>
            {categories.map((categorie) => (
              <option key={categorie} value={categorie}>{categorie}</option>
            ))}
          </select>

          <input
            type="number"
            min="0"
            placeholder="Prix max (DH)"
            value={prixMax}
            onChange={(event) => setPrixMax(event.target.value)}
          />

          <select value={tri} onChange={(event) => setTri(event.target.value)}>
            <option value="pertinence">{enRecherche ? "Plus similaires" : "Par défaut"}</option>
            <option value="prix-asc">Prix croissant</option>
            <option value="prix-desc">Prix décroissant</option>
          </select>

          <button className="lien" onClick={reinitialiserFiltres}>
            Réinitialiser
          </button>
        </div>

        {listeAffichee.length === 0 ? (
          <p className="vide">Aucun produit ne correspond aux filtres.</p>
        ) : (
          <div className="grille">
            {listeAffichee.map(afficherCarte)}
          </div>
        )}
      </>
    )
  }

  return (
    <div className="site">
      <header className="entete">
        <div className="entete-contenu">
          <span className="logo" onClick={() => setProduitChoisi(null)}>
            🛍️ Svente
          </span>
          <span className="slogan">Recherche de produits par image</span>
        </div>
      </header>

      <main className="page">{contenu}</main>

      <footer className="pied">
        <p>© 2026 Svente — Mini-projet CBIR</p>
        <p>Réalisé par Zineb Benserrar & Khawla El Alimi</p>
      </footer>
    </div>
  )
}

export default App