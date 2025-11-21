# Documentation API

## URL de Base

```
http://localhost:8000
```

## Endpoints

### 1. Page d'Accueil

**GET /**

Retourne les informations sur l'API et la liste des endpoints disponibles.

**Réponse:**
```json
{
  "message": "Moteur de Recherche Intelligent - API",
  "version": "1.0.0",
  "endpoints": {
    "search": "/search",
    "summary": "/summary",
    "question": "/question",
    "upload": "/upload",
    "add_text": "/add-text",
    "stats": "/stats",
    "clear": "/clear"
  }
}
```

---

### 2. Recherche Sémantique

**POST /search**

Effectue une recherche sémantique dans la base de documents.

**Body:**
```json
{
  "query": "votre recherche",
  "n_results": 5
}
```

**Paramètres:**
- `query` (string, requis) : La requête de recherche
- `n_results` (integer, optionnel) : Nombre de résultats (défaut: 5)

**Réponse:**
```json
{
  "success": true,
  "query": "intelligence artificielle",
  "results": [
    {
      "rank": 1,
      "text": "Contenu du document...",
      "metadata": {
        "filename": "doc.pdf",
        "chunk_index": 0
      },
      "relevance_score": 0.87,
      "id": "uuid-123"
    }
  ],
  "total_results": 5
}
```

**Exemple cURL:**
```bash
curl -X POST "http://localhost:8000/search" \
  -H "Content-Type: application/json" \
  -d '{"query": "machine learning", "n_results": 3}'
```

---

### 3. Génération de Résumé

**POST /summary**

Génère un résumé contextuel basé sur la recherche sémantique.

**Body:**
```json
{
  "query": "votre requête",
  "n_results": 5
}
```

**Paramètres:**
- `query` (string, requis) : La requête pour le résumé
- `n_results` (integer, optionnel) : Nombre de sources (défaut: 5)

**Réponse:**
```json
{
  "success": true,
  "query": "deep learning",
  "summary": "Résumé contextuel pour la requête: 'deep learning'\n\nDocuments les plus pertinents:\n\n[Source 1] (Pertinence: 92.50%)\nLe deep learning est...",
  "sources": [
    {
      "rank": 1,
      "text": "Texte complet de la source...",
      "preview": "Aperçu de 200 caractères...",
      "relevance": 0.925,
      "metadata": {}
    }
  ],
  "total_sources": 5,
  "all_context": [...]
}
```

**Exemple cURL:**
```bash
curl -X POST "http://localhost:8000/summary" \
  -H "Content-Type: application/json" \
  -d '{"query": "qu'\''est-ce que le NLP", "n_results": 3}'
```

---

### 4. Réponse à une Question

**POST /question**

Répond à une question en utilisant RAG (Retrieval Augmented Generation).

**Body:**
```json
{
  "question": "votre question",
  "n_results": 5
}
```

**Paramètres:**
- `question` (string, requis) : La question à poser
- `n_results` (integer, optionnel) : Nombre de sources (défaut: 5)

**Réponse:**
```json
{
  "success": true,
  "question": "Comment fonctionne un réseau de neurones ?",
  "answer": "Basé sur les documents disponibles, voici ce que j'ai trouvé:\n\nUn réseau de neurones artificiel...",
  "confidence": 0.85,
  "sources": [
    {
      "text": "Texte de la source...",
      "relevance": 0.85,
      "metadata": {}
    }
  ]
}
```

**Score de confiance:**
- `> 0.7` : Confiance élevée
- `0.5 - 0.7` : Confiance moyenne
- `< 0.5` : Confiance faible

**Exemple cURL:**
```bash
curl -X POST "http://localhost:8000/question" \
  -H "Content-Type: application/json" \
  -d '{"question": "Quelles sont les applications du machine learning ?", "n_results": 5}'
```

---

### 5. Upload de Document

**POST /upload**

Upload et indexe un document dans la base vectorielle.

**Body:** Multipart form-data

**Paramètres:**
- `file` (file, requis) : Le fichier à uploader

**Formats supportés:**
- `.pdf` : Documents PDF
- `.docx` : Documents Word
- `.txt` : Fichiers texte
- `.md` : Fichiers Markdown

**Réponse:**
```json
{
  "success": true,
  "message": "Document 'exemple.pdf' indexé avec succès",
  "filename": "exemple.pdf",
  "chunks_created": 12,
  "total_characters": 5432
}
```

**Exemple cURL:**
```bash
curl -X POST "http://localhost:8000/upload" \
  -F "file=@/chemin/vers/document.pdf"
```

**Exemple Python:**
```python
import requests

files = {'file': open('document.pdf', 'rb')}
response = requests.post('http://localhost:8000/upload', files=files)
print(response.json())
```

---

### 6. Ajout de Texte Direct

**POST /add-text**

Ajoute du texte directement à l'index sans passer par un fichier.

**Body:**
```json
{
  "text": "Votre texte ici...",
  "metadata": {
    "source": "ma_source",
    "author": "John Doe"
  }
}
```

**Paramètres:**
- `text` (string, requis) : Le texte à indexer
- `metadata` (object, optionnel) : Métadonnées personnalisées

**Réponse:**
```json
{
  "success": true,
  "message": "Texte indexé avec succès",
  "chunks_created": 3,
  "total_characters": 1234
}
```

**Exemple cURL:**
```bash
curl -X POST "http://localhost:8000/add-text" \
  -H "Content-Type: application/json" \
  -d '{"text": "Le machine learning est une branche de l'\''IA...", "metadata": {"topic": "AI"}}'
```

---

### 7. Statistiques

**GET /stats**

Retourne les statistiques de la base de données vectorielle.

**Réponse:**
```json
{
  "success": true,
  "total_documents": 42,
  "collection_name": "documents",
  "supported_formats": [".txt", ".pdf", ".docx", ".md"]
}
```

**Exemple cURL:**
```bash
curl http://localhost:8000/stats
```

---

### 8. Vider la Base

**DELETE /clear**

Supprime tous les documents de la base de données.

**⚠️ Attention:** Cette opération est irréversible !

**Réponse:**
```json
{
  "success": true,
  "message": "Base de données vidée avec succès"
}
```

**Exemple cURL:**
```bash
curl -X DELETE "http://localhost:8000/clear"
```

---

## Codes d'Erreur

### 400 Bad Request
Requête invalide (paramètres manquants, format non supporté, etc.)

```json
{
  "detail": "Format non supporté. Formats acceptés: .txt, .pdf, .docx, .md"
}
```

### 500 Internal Server Error
Erreur serveur (erreur de traitement, base de données, etc.)

```json
{
  "detail": "Erreur lors du traitement: description de l'erreur"
}
```

---

## Documentation Interactive

FastAPI génère automatiquement une documentation interactive accessible à :

**Swagger UI:**
```
http://localhost:8000/docs
```

**ReDoc:**
```
http://localhost:8000/redoc
```

---

## Exemples d'Intégration

### JavaScript / Node.js

```javascript
// Recherche
async function search(query) {
  const response = await fetch('http://localhost:8000/search', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ query, n_results: 5 })
  });
  return await response.json();
}

// Upload
async function uploadFile(file) {
  const formData = new FormData();
  formData.append('file', file);
  
  const response = await fetch('http://localhost:8000/upload', {
    method: 'POST',
    body: formData
  });
  return await response.json();
}
```

### Python

```python
import requests

# Recherche
def search(query, n_results=5):
    url = "http://localhost:8000/search"
    data = {"query": query, "n_results": n_results}
    response = requests.post(url, json=data)
    return response.json()

# Question
def ask_question(question, n_results=5):
    url = "http://localhost:8000/question"
    data = {"question": question, "n_results": n_results}
    response = requests.post(url, json=data)
    return response.json()

# Upload
def upload_document(file_path):
    url = "http://localhost:8000/upload"
    files = {'file': open(file_path, 'rb')}
    response = requests.post(url, files=files)
    return response.json()
```

### cURL Scripts

```bash
#!/bin/bash

# Fonction de recherche
search() {
  curl -s -X POST "http://localhost:8000/search" \
    -H "Content-Type: application/json" \
    -d "{\"query\": \"$1\", \"n_results\": ${2:-5}}"
}

# Utilisation
search "machine learning" 3
```

---

## Limites et Performances

### Limites
- **Taille de fichier** : Pas de limite stricte, mais les gros fichiers (>100MB) peuvent prendre du temps
- **Taille de chunk** : 500 caractères par défaut
- **Concurrent requests** : Dépend de votre configuration serveur

### Optimisation
- Les embeddings sont calculés en batch pour les performances
- ChromaDB utilise HNSW pour une recherche rapide
- Premier chargement du modèle : ~5-10 secondes
- Recherches suivantes : < 1 seconde

---

## CORS

L'API est configurée pour accepter toutes les origines (`*`) en développement. En production, configurez les origines autorisées dans `main.py` :

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://votre-domaine.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

**Version:** 1.0.0  
**Auteur:** MiniMax Agent
