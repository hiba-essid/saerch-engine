<div align="center">

# 🔍 Moteur de Recherche Intelligent

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active-success.svg)]()

*Un moteur de recherche intelligent avec génération de résumés contextuels et système de questions-réponses*

[Démarrage Rapide](#-démarrage-rapide) • [Fonctionnalités](#-fonctionnalités) • [Documentation](#-api-rest) • [Contribution](#-contribution)

</div>

---

## 📋 Table des Matières

- [Démarrage Rapide](#-démarrage-rapide)
- [Fonctionnalités](#-fonctionnalités)
- [Installation](#-installation)
- [Utilisation](#-guide-dutilisation)
- [Architecture](#-architecture)
- [API](#-api-rest)
- [Configuration](#-configuration)
- [Limitations](#-limitations-et-considérations)
- [Roadmap](#-roadmap)
- [Contribution](#-contribution)
- [Licence](#-licence)

---

## 🚀 Démarrage Rapide

### Windows
```cmd
# Double-cliquez simplement sur start.bat
start.bat
```

### Linux / macOS
```bash
# Lancez le script de démarrage
./start.sh
```

> 💡 Le navigateur s'ouvre automatiquement sur http://localhost:3000

## ✨ Fonctionnalités

<table>
<tr>
<td width="50%">

### 🔍 Recherche Intelligente
- Recherche par mots-clés avec scoring de pertinence
- Classement automatique des résultats
- Filtrage par nombre de résultats (3, 5, 10, 15)
- Métadonnées enrichies pour chaque résultat

</td>
<td width="50%">

### 📝 Génération de Résumés
- Résumés contextuels automatiques
- Agrégation multi-sources
- Citations et références complètes
- Score de pertinence par source

</td>
</tr>
<tr>
<td width="50%">

### ❓ Questions-Réponses
- Questions en langage naturel
- Réponses basées sur vos documents
- Score de confiance (haute/moyenne/faible)
- Sources détaillées pour vérification

</td>
<td width="50%">

### 🎯 Interface Moderne
- Design responsive et intuitif
- Upload par glisser-déposer
- 3 modes : Recherche, Résumé, Question
- Statistiques en temps réel

</td>
</tr>
</table>

### 🌟 Points Forts

- ⚡ **Rapide & Léger** - Pas de dépendances ML lourdes
- 🔒 **100% Local** - Vos données restent privées
- 🐍 **Compatible** - Python 3.8+ (testé avec 3.13)
- 📤 **Multi-formats** - TXT, MD, PDF*, DOCX*
- 🎨 **Interface moderne** - Design soigné et responsive

<sub>* Support basique pour PDF et DOCX</sub>

## 📦 Installation

### Prérequis

| Logiciel | Version | Statut |
|----------|---------|--------|
| Python | 3.8+ | ✅ Requis |
| pip | Dernière | ✅ Requis |
| Navigateur | Moderne | ✅ Requis |

### Installation Automatique

#### Windows
```cmd
# Méthode 1 : Script automatique (recommandé)
start.bat

# Méthode 2 : Manuel
cd backend
python main_simple.py
# Dans un nouveau terminal:
cd frontend
python -m http.server 3000
```

#### Linux / macOS
```bash
# Méthode 1 : Script automatique (recommandé)
chmod +x start.sh
./start.sh

# Méthode 2 : Manuel
# Terminal 1
cd backend
python3 main_simple.py

# Terminal 2
cd frontend
python3 -m http.server 3000
```

### Installation des Dépendances (Optionnel)

```bash
# Pour la version complète avec ML
cd backend
pip install -r requirements.txt
```

## 🎮 Guide d'Utilisation

### 1️⃣ Indexation de Documents

<details>
<summary><b>📤 Upload de Fichiers</b></summary>

1. Glissez-déposez un fichier dans la zone d'upload
2. Ou cliquez pour sélectionner un fichier
3. Formats supportés : TXT, MD (recommandé), PDF*, DOCX*
4. Le document est automatiquement découpé et indexé

</details>

<details>
<summary><b>✍️ Ajout de Texte Direct</b></summary>

1. Cliquez sur la zone "Ajouter du texte"
2. Collez ou tapez votre contenu
3. Cliquez sur "Indexer le texte"
4. Confirmation avec nombre de chunks créés

</details>

### 2️⃣ Modes de Recherche

#### 🔍 Mode Recherche
```
Exemple : "Python programmation"
→ Trouve tous les documents contenant ces mots
→ Affiche les résultats triés par pertinence
```

#### 📝 Mode Résumé
```
Exemple : "résume les frameworks Python"
→ Génère un résumé structuré
→ Affiche les sources avec scores
```

#### ❓ Mode Question
```
Exemple : "Qu'est-ce que Django ?"
→ Extrait la réponse la plus pertinente
→ Affiche le score de confiance et les sources
```

### 3️⃣ Paramètres

- **Nombre de résultats** : 3, 5, 10 ou 15
- **Mode de recherche** : Recherche, Résumé ou Question
- **Statistiques** : Nombre de documents indexés

## 🏗️ Architecture

### Stack Technique

```
┌─────────────────────────────────────────┐
│          Frontend (Port 3000)           │
│  HTML5 • CSS3 • JavaScript (Vanilla)    │
└──────────────┬──────────────────────────┘
               │ HTTP/REST
               ▼
┌─────────────────────────────────────────┐
│          Backend (Port 8000)            │
│  FastAPI • Python 3.8+                  │
│  ├─ API REST                            │
│  ├─ Moteur de recherche                 │
│  ├─ Générateur de résumés               │
│  └─ Système Q&A                         │
└──────────────┬──────────────────────────┘
               │
               ▼
┌─────────────────────────────────────────┐
│        Stockage (In-Memory)             │
│  Documents • Chunks • Métadonnées       │
└─────────────────────────────────────────┘
```

### Structure du Projet

```
search-engine/
├── 📁 backend/
│   ├── 🐍 main_simple.py          # API FastAPI (production)
│   ├── 🐍 main_fixed.py           # Version avec corrections
│   ├── 🐍 vector_store.py         # Gestion vectorielle
│   ├── 🐍 rag_engine.py           # Moteur RAG
│   ├── 🐍 document_processor.py   # Traitement docs
│   └── 📄 requirements.txt        # Dépendances
├── 📁 frontend/
│   ├── 📄 index.html              # Interface principale
│   ├── 🎨 styles.css              # Styles modernes
│   └── ⚙️ script.js               # Logique client
├── 📁 data/
│   ├── 📝 exemple_ia.md           # Exemple IA
│   └── 📝 exemple_climat.md       # Exemple climat
├── 📁 docs/                       # Documentation
├── 🚀 start.bat                   # Démarrage Windows
└── 📖 README.md                   # Ce fichier
```

### Technologies Utilisées

| Catégorie | Technologie | Version | Usage |
|-----------|-------------|---------|-------|
| **Backend** | FastAPI | 0.104+ | Framework web |
| | Python | 3.8+ | Langage principal |
| | Uvicorn | Latest | Serveur ASGI |
| **Frontend** | HTML5 | - | Structure |
| | CSS3 | - | Design |
| | JavaScript | ES6+ | Interactivité |
| **Outils** | Git | - | Versioning |
| | curl | - | Tests API |

## 📡 API REST

### Documentation Interactive

Une fois le serveur démarré, accédez à :
- **Swagger UI** : http://localhost:8000/docs
- **ReDoc** : http://localhost:8000/redoc

### Endpoints

#### 🔍 Recherche
```http
POST /search
Content-Type: application/json

{
  "query": "intelligence artificielle",
  "n_results": 5
}
```

**Réponse :**
```json
{
  "success": true,
  "query": "intelligence artificielle",
  "results": [
    {
      "rank": 1,
      "text": "L'intelligence artificielle...",
      "relevance_score": 0.95,
      "metadata": {...}
    }
  ],
  "total_results": 1
}
```

#### 📝 Résumé
```http
POST /summary
Content-Type: application/json

{
  "query": "résume l'IA",
  "n_results": 3
}
```

#### ❓ Question
```http
POST /question
Content-Type: application/json

{
  "question": "Qu'est-ce que le machine learning?",
  "n_results": 3
}
```

#### 📤 Ajout de Texte
```http
POST /add-text
Content-Type: application/json

{
  "text": "Votre texte ici...",
  "metadata": {
    "source": "manuel",
    "author": "John Doe"
  }
}
```

#### 📊 Statistiques
```http
GET /stats
```

**Réponse :**
```json
{
  "success": true,
  "total_documents": 42,
  "collection_name": "documents",
  "mode": "simplified_v2"
}
```

#### 🗑️ Vider la Base
```http
DELETE /clear
```

## ⚙️ Configuration

### Personnalisation des Paramètres

#### Ports Serveurs

**Backend** (`backend/main_simple.py`, ligne finale) :
```python
uvicorn.run(app, host="0.0.0.0", port=8000)  # Modifiez le port ici
```

**Frontend** :
```bash
python -m http.server 3000  # Remplacez 3000 par votre port
```

> ⚠️ Si vous changez le port backend, mettez à jour `frontend/script.js` ligne 2

#### Découpage des Documents

**Chunk Size** (`backend/main_simple.py`, ligne ~160) :
```python
chunk_size = 500  # Taille en caractères
overlap = 50      # Chevauchement entre chunks
```

**Recommandations :**
- Documents courts : 300-400 caractères
- Documents moyens : 500-700 caractères
- Documents longs : 800-1000 caractères

#### Variables d'Environnement

Créez un fichier `.env` (optionnel) :
```env
API_PORT=8000
FRONTEND_PORT=3000
DEBUG_MODE=false
MAX_UPLOAD_SIZE=10485760  # 10MB
```

## ⚠️ Limitations et Considérations

### Version Actuelle (Mode Simplifié)

| Aspect | Statut | Description |
|--------|--------|-------------|
| 🔍 **Recherche** | ⚠️ Mots-clés | Recherche littérale, pas sémantique |
| 💾 **Persistance** | ⚠️ Mémoire | Données perdues au redémarrage |
| 📄 **Formats** | ⚠️ Limité | TXT/MD complets, PDF/DOCX basiques |
| 🌐 **Multilingue** | ✅ Supporté | Français, Anglais, etc. |
| ⚡ **Performance** | ✅ Rapide | < 100ms par requête |
| 🔒 **Sécurité** | ✅ Local | Données 100% locales |

### Points d'Attention

- **Recherche Sémantique** : Utilise des mots-clés exacts, pas de compréhension du sens
- **Stockage Temporaire** : Les documents ne sont pas sauvegardés entre les sessions
- **Formats Limités** : Support complet uniquement pour TXT et Markdown
- **Taille Maximale** : Recommandé < 10MB par fichier
- **Concurrence** : Mono-utilisateur (une session à la fois)

### Migration vers ML Complet

Pour une recherche sémantique complète, installez :
```bash
pip install chromadb sentence-transformers
# Utilisez main.py au lieu de main_simple.py
```

## 🗺️ Roadmap

### Version 2.0 (En Cours)
- [x] Interface moderne et responsive
- [x] Système de questions-réponses
- [x] Génération de résumés
- [x] API REST complète
- [ ] Tests unitaires (80% couverture)
- [ ] Documentation complète

### Version 2.1 (Prévu Q1 2026)
- [ ] 🧠 Recherche sémantique avec embeddings
- [ ] 💾 Persistance des données (SQLite)
- [ ] 📄 Support PDF complet avec OCR
- [ ] 🌙 Mode sombre
- [ ] 🔐 Authentification basique

### Version 3.0 (Prévu Q2 2026)
- [ ] 🤖 Intégration LLM (GPT/Llama)
- [ ] 👥 Multi-utilisateurs
- [ ] 📊 Dashboard analytics
- [ ] 🌍 API publique
- [ ] 🐳 Docker support

### Idées Futures
- [ ] Plugin VS Code
- [ ] Extension Chrome
- [ ] Application mobile
- [ ] Export Notion/Obsidian

---

## 🐛 Dépannage

<details>
<summary><b>❌ Le backend ne démarre pas</b></summary>

```bash
# Vérifier Python
python --version

# Vérifier le port
netstat -ano | findstr :8000

# Tuer le processus si nécessaire
taskkill /F /PID [PID]
```
</details>

<details>
<summary><b>❌ "Failed to fetch" dans le navigateur</b></summary>

1. Vérifiez que le backend est démarré (fenêtre CMD ouverte)
2. Rafraîchissez la page (F5)
3. Vérifiez l'URL : http://localhost:3000
4. Consultez la console (F12) pour les erreurs détaillées
</details>

<details>
<summary><b>❌ Pas de résultats dans la recherche</b></summary>

1. Vérifiez qu'au moins un document est indexé (voir Statistiques)
2. Essayez des mots-clés plus simples
3. La recherche est sensible à l'orthographe
4. Utilisez des mots complets, pas de stemming
</details>

<details>
<summary><b>❌ Les serveurs se ferment immédiatement</b></summary>

- Utilisez `start.bat` au lieu du lancement manuel
- Gardez les fenêtres CMD ouvertes
- Vérifiez les logs d'erreur dans les fenêtres
</details>

---

## 🤝 Contribution

Les contributions sont les bienvenues ! Voici comment participer :

### Processus de Contribution

1. **Fork** le projet
2. **Clone** votre fork
   ```bash
   git clone https://github.com/votre-username/search-engine.git
   ```
3. **Créez** une branche
   ```bash
   git checkout -b feature/AmazingFeature
   ```
4. **Committez** vos changements
   ```bash
   git commit -m 'Add: AmazingFeature'
   ```
5. **Push** vers la branche
   ```bash
   git push origin feature/AmazingFeature
   ```
6. **Ouvrez** une Pull Request

### Guidelines

- 📝 Code commenté en français
- ✅ Tests pour les nouvelles fonctionnalités
- 📖 Documentation mise à jour
- 🎨 Respect du style de code existant

### Code de Conduite

Soyez respectueux, inclusif et professionnel. Voir [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

---

## 📄 Licence

Ce projet est sous licence **MIT** - voir le fichier [LICENSE](LICENSE) pour plus de détails.

```
MIT License - Copyright (c) 2025

Permission is hereby granted, free of charge, to any person obtaining a copy...
```

---

## 👥 Équipe & Remerciements

### Développeurs Principaux

- **Développement Initial** : MiniMax Agent
- **Architecture & Stabilisation** : GitHub Copilot
- **Maintenance** : Communauté Open Source

### Remerciements

- 🙏 [FastAPI](https://fastapi.tiangolo.com/) pour le framework excellent
- 🙏 Communauté Python pour les outils et bibliothèques
- 🙏 Tous les contributeurs et utilisateurs

---

## 📞 Support & Contact

### 📚 Documentation

- **Guide Complet** : [docs/](./docs/)
- **API Reference** : http://localhost:8000/docs
- **Examples** : [docs/exemples.py](./docs/exemples.py)

### 💬 Communauté

- **Issues** : [GitHub Issues](https://github.com/votre-org/search-engine/issues)
- **Discussions** : [GitHub Discussions](https://github.com/votre-org/search-engine/discussions)
- **Email** : support@votre-domaine.com

### 🐛 Signaler un Bug

Utilisez le [template d'issue](https://github.com/votre-org/search-engine/issues/new?template=bug_report.md) pour signaler un bug.

---

<div align="center">

### ⭐ Si ce projet vous aide, n'oubliez pas de mettre une étoile !

**[⬆ Retour en haut](#-moteur-de-recherche-intelligent)**

---

*Fait avec ❤️ par la communauté Open Source*

[![GitHub stars](https://img.shields.io/github/stars/votre-org/search-engine?style=social)](https://github.com/votre-org/search-engine)
[![GitHub forks](https://img.shields.io/github/forks/votre-org/search-engine?style=social)](https://github.com/votre-org/search-engine/fork)
[![GitHub watchers](https://img.shields.io/github/watchers/votre-org/search-engine?style=social)](https://github.com/votre-org/search-engine)

*Dernière mise à jour : Novembre 2025 • Version 2.0*

</div>

