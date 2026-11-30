import { useState } from "react"

function App() {
  const [image, setImage] = useState(null)
  const [apercu, setApercu] = useState(null)
  const [resultats, setResultats] = useState([])
  const [message, setMessage] = useState("")
  const [chargement, setChargement] = useState(false)
  const [erreur, setErreur] = useState("")

  function choisirImage(event) {
    const fichier = event.target.files[0]
    if (fichier) {
      setImage(fichier)
      setApercu(URL.createObjectURL(fichier))
    }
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
    <div>
      <h1>Recherche par image</h1>
      <p>Choisissez une photo pour trouver des produits similaires.</p>

      <input type="file" accept="image/*" onChange={choisirImage} />

      {apercu && <img src={apercu} alt="Aperçu" width="200" />}

      <button onClick={lancerRecherche} disabled={!image || chargement}>
        Rechercher
      </button>

      {chargement && <p>Analyse en cours...</p>}
      {erreur && <p style={{ color: "red" }}>{erreur}</p>}
      {message && <p>{message}</p>}

      <div>
        {resultats.map((resultat, index) => (
          <div key={index}>
            <img src={"http://127.0.0.1:5000/" + resultat[0]} alt="Produit" width="150" />
            <p>Score : {Math.round(resultat[1] * 100)} %</p>
          </div>
        ))}
      </div>
    </div>
  )
}

export default App