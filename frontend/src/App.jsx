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

  return (
    <div>
      <h1>Recherche par image</h1>
      <p>Choisissez une photo pour trouver des produits similaires.</p>

      <input type="file" accept="image/*" onChange={choisirImage} />

      {apercu && <img src={apercu} alt="Aperçu" width="200" />}
    </div>
  )
}

export default App