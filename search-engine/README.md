# Moteur de Recherche Intelligent

Un moteur de recherche sémantique avancé avec RAG (Retrieval Augmented Generation) et génération de résumés contextuels.

## 🚀 Fonctionnalités

### ✨ Recherche Sémantique
- Recherche basée sur le sens plutôt que les mots-clés exacts
- Utilise des embeddings vectoriels pour comprendre le contexte
- Résultats classés par pertinence sémantique

### 📝 RAG (Retrieval Augmented Generation)
- Génération de résumés contextuels
- Réponses à des questions basées sur vos documents
- Score de confiance pour chaque réponse

### 📚 Support Multi-Formats
- **PDF** : Documents PDF
- **DOCX** : Documents Word
- **TXT** : Fichiers texte
- **MD** : Fichiers Markdown

### 🎯 Interface Intuitive
- Interface web moderne et responsive
- 3 modes de recherche : Recherche, Résumé, Question
- Upload par glisser-déposer
- Statistiques en temps réel

## 🛠️ Technologies

### Backend
- **FastAPI** : Framework web moderne et rapide
- **ChromaDB** : Base de données vectorielle
- **Sentence Transformers** : Modèles d'embeddings multilingues
- **PyPDF2 & python-docx** : Traitement de documents

### Frontend
- **HTML5/CSS3** : Interface moderne
- **JavaScript** : Interactions dynamiques
- **SVG Icons** : Icônes vectorielles

## 📦 Installation

### Prérequis
- Python 3.8+
- pip ou uv

### Étapes

1. **Installer les dépendances backend**
```bash
cd backend
pip install -r requirements.txt
# ou avec uv
uv pip install -r requirements.txt
```

2. **Lancer le serveur backend**
```bash
python main.py
```

Le serveur démarre sur `http://localhost:8000`

3. **Ouvrir l'interface web**
```bash
cd ../frontend
# Ouvrir index.html dans un navigateur
# ou utiliser un serveur HTTP simple
python -m http.server 3000
```

L'interface sera accessible sur `http://localhost:3000`

## 🎮 Utilisation

### 1. Indexer des Documents

#### Via l'interface web
- Glissez-déposez un fichier dans la zone d'upload
- Ou cliquez pour sélectionner un fichier
- Le document sera automatiquement traité et indexé

#### Via du texte direct
- Collez votre texte dans la zone de texte
- Cliquez sur "Indexer le texte"

### 2. Effectuer des Recherches

#### Mode Recherche
- Entrez une requête de recherche
- Obtenez les documents les plus pertinents
- Voir le score de pertinence pour chaque résultat

#### Mode Résumé
- Entrez une requête
- Obtenez un résumé contextuel basé sur vos documents
- Voir les sources utilisées

#### Mode Question
- Posez une question en langage naturel
- Obtenez une réponse basée sur vos documents
- Voir le score de confiance

### 3. Paramètres
- **Nombre de résultats** : Choisissez combien de résultats afficher (3, 5, 10, 15)

## 🔧 Architecture

```
search-engine/
├── backend/
│   ├── main.py                 # API FastAPI
│   ├── vector_store.py         # Gestion ChromaDB
│   ├── rag_engine.py           # Moteur RAG
│   ├── document_processor.py   # Traitement documents
│   └── requirements.txt        # Dépendances Python
├── frontend/
│   ├── index.html             # Interface web
│   ├── styles.css             # Styles
│   └── script.js              # Logique JavaScript
├── data/                       # Répertoire données
└── docs/                       # Documentation
```

## 📡 API Endpoints

### `GET /`
Point d'entrée de l'API avec la liste des endpoints

### `POST /search`
Recherche sémantique
```json
{
  "query": "votre recherche",
  "n_results": 5
}
```

### `POST /summary`
Génération de résumé
```json
{
  "query": "votre requête",
  "n_results": 5
}
```

### `POST /question`
Réponse à une question
```json
{
  "question": "votre question",
  "n_results": 5
}
```

### `POST /upload`
Upload d'un document
- Multipart form-data avec le fichier

### `POST /add-text`
Ajout de texte direct
```json
{
  "text": "votre texte",
  "metadata": {}
}
```

### `GET /stats`
Statistiques de la base de données

### `DELETE /clear`
Vider la base de données

## 🧠 Comment ça Marche ?

### 1. Vectorisation
Les documents sont convertis en vecteurs d'embeddings qui capturent leur sens sémantique. Le modèle `paraphrase-multilingual-MiniLM-L12-v2` est utilisé pour supporter le français et d'autres langues.

### 2. Chunking
Les longs documents sont découpés en chunks (morceaux) avec un léger chevauchement pour maintenir le contexte.

### 3. Recherche Vectorielle
Lors d'une recherche, la requête est également vectorisée et comparée aux vecteurs stockés en utilisant la similarité cosinus.

### 4. RAG
Le moteur RAG récupère les chunks les plus pertinents et les utilise pour générer des résumés ou répondre à des questions.

## 🎯 Cas d'Usage

- **Base de connaissances** : Indexez vos documents et posez des questions
- **Recherche documentaire** : Trouvez rapidement les informations pertinentes
- **Analyse de corpus** : Générez des résumés de grandes collections de documents
- **Assistant personnel** : Créez votre assistant basé sur vos propres documents

## 🔒 Limitations

- **Environnement Local** : Les données restent locales
- **Taille des documents** : Les très gros documents sont découpés en chunks
- **Génération** : Les résumés et réponses sont basés uniquement sur le contenu indexé

## 🤝 Contribution

Ce projet est open source. N'hésitez pas à contribuer ou à l'adapter à vos besoins !

## 📄 Licence

MIT License

## 👨‍💻 Auteur

MiniMax Agent

---

**Note** : Ce moteur de recherche utilise uniquement des modèles open source et fonctionne entièrement en local.
