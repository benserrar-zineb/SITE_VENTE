import { useState, useEffect } from "react"
import "./App.css"

function App() {
  const [image, setImage] = useState(null)
  const [apercu, setApercu] = useState(null)
  const [resultats, setResultats] = useState([])
  const [message, setMessage] = useState("")
  const [chargement, setChargement] = useState(false)
  const [erreur, setErreur] = useState("")
  const [suggestions, setSuggestions] = useState([])
  const [produitChoisi, setProduitChoisi] = useState(null)

  useEffect(() => {
    fetch("http://127.0.0.1:5000/produits/aleatoires")
      .then((reponse) => reponse.json())
      .then((donnees) => setSuggestions(donnees))
      .catch(() => setErreur("Impossible de charger les produits."))
  }, [])

  function choisirImage(event) {
    const fichier = event.target.files[0]
    if (fichier) {
      setImage(fichier)
      setApercu(URL.createObjectURL(fichier))
    }
  }

  function annulerImage() {
    setImage(null)
    setApercu(null)
    setResultats([])
    setMessage("")
    setErreur("")
    document.getElementById("champ-image").value = ""
  }

  async function lancerRecherche() {
    setChargement(true)
    setErreur("")
    setMessage("")
    setResultats([])

    const formData = new FormData()
    formData.append("image", image)

    try {
      const reponse = await fetch("http://127.0.0.1:5000/recherche", {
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

  async function ouvrirProduit(id) {
    try {
      const reponse = await fetch("http://127.0.0.1:5000/produit/" + id)
      const donnees = await reponse.json()
      if (reponse.ok) {
        setProduitChoisi(donnees)
      } else {
        setErreur(donnees.erreur)
      }
    } catch (e) {
      setErreur("Impossible de contacter le serveur.")
    }
  }

  if (produitChoisi) {
    return (
      <div className="page">
        <button className="bouton" onClick={() => setProduitChoisi(null)}>
          ← Retour
        </button>

        <div className="fiche">
          <img src={"http://127.0.0.1:5000/" + produitChoisi.chemin_image} alt={produitChoisi.nom} />
          <div className="fiche-infos">
            <h2>{produitChoisi.nom}</h2>
            <p><strong>Marque :</strong> {produitChoisi.marque}</p>
            <p><strong>Catégorie :</strong> {produitChoisi.categorie}</p>
            <p className="prix">{produitChoisi.prix} DH</p>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="page">
      <h1>Recherche par image</h1>
      <p>Choisissez une photo pour trouver des produits similaires.</p>

      <div className="zone-recherche">
        <input id="champ-image" type="file" accept="image/*" onChange={choisirImage} />

        {apercu && <img className="apercu" src={apercu} alt="Aperçu" />}

        <div>
          <button className="bouton" onClick={lancerRecherche} disabled={!image || chargement}>
            Rechercher
          </button>

          {image && (
            <button className="bouton bouton-annuler" onClick={annulerImage}>
              Annuler
            </button>
          )}
        </div>

        {chargement && <p>Analyse en cours...</p>}
        {erreur && <p className="erreur">{erreur}</p>}
        {message && <p>{message}</p>}
      </div>

      {resultats.length > 0 && (
        <>
          <h2>Résultats</h2>
          <div className="grille">
            {resultats.map((produit) => (
              <div className="carte" key={produit.id} onClick={() => ouvrirProduit(produit.id)}>
                <img src={"http://127.0.0.1:5000/" + produit.chemin_image} alt={produit.nom} />
                <p className="nom">{produit.nom}</p>
                <p className="categorie">{produit.categorie}</p>
                <p className="prix">{produit.prix} DH</p>
                <p>Similarité : {Math.round(produit.score * 100)} %</p>
              </div>
            ))}
          </div>
        </>
      )}

      {resultats.length === 0 && (
        <>
          <h2>Produits suggérés</h2>
          <div className="grille">
            {suggestions.map((produit) => (
              <div className="carte" key={produit.id} onClick={() => ouvrirProduit(produit.id)}>
                <img src={"http://127.0.0.1:5000/" + produit.chemin_image} alt={produit.nom} />
                <p className="nom">{produit.nom}</p>
                <p className="categorie">{produit.categorie}</p>
                <p className="prix">{produit.prix} DH</p>
              </div>
            ))}
          </div>
        </>
      )}
    </div>
  )
}

export default App