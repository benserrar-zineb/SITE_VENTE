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
      setResultats(donnees.resultats)
      setMessage(donnees.message)
    } catch (e) {
      setErreur("Impossible de contacter le serveur.")
    }

    setChargement(false)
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

      <div className="grille">
        {resultats.map((resultat, index) => (
          <div className="carte" key={index}>
            <img src={"http://127.0.0.1:5000/" + resultat[0]} alt="Produit" />
            <p>Catégorie : {resultat[0].split("/")[1]}</p>
            <p>Score : {Math.round(resultat[1] * 100)} %</p>
          </div>
        ))}
      </div>

      {resultats.length === 0 && (
        <>
          <h2>Produits suggérés</h2>
          <div className="grille">
            {suggestions.map((produit) => (
              <div className="carte" key={produit.id}>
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