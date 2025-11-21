# Guide de Démarrage Rapide

## Démarrage en 3 Étapes

### Étape 1 : Installation des Dépendances

```bash
cd backend
pip install -r requirements.txt
```

### Étape 2 : Lancer le Serveur Backend

```bash
python main.py
```

Le serveur démarre sur `http://localhost:8000`

### Étape 3 : Ouvrir l'Interface Web

Dans un nouveau terminal :

```bash
cd frontend
# Option 1: Ouvrir directement index.html dans le navigateur
# Option 2: Utiliser un serveur HTTP
python -m http.server 3000
```

Accéder à `http://localhost:3000`

## Premier Test

### 1. Indexer des Documents

**Option A : Upload de fichier**
- Glissez-déposez un fichier PDF, DOCX, TXT ou MD
- Ou cliquez sur la zone d'upload pour sélectionner

**Option B : Texte direct**
- Copiez le contenu de `data/exemple_ia.md` ou `data/exemple_climat.md`
- Collez dans la zone de texte
- Cliquez sur "Indexer le texte"

### 2. Effectuer une Recherche

**Mode Recherche** (par défaut)
```
Recherche: "apprentissage automatique"
```
→ Obtenez les passages pertinents sur l'IA

**Mode Résumé**
```
Requête: "qu'est-ce que le deep learning"
```
→ Obtenez un résumé contextuel

**Mode Question**
```
Question: "quelles sont les solutions pour le climat ?"
```
→ Obtenez une réponse avec score de confiance

## Exemples de Requêtes

### Après avoir indexé exemple_ia.md

**Recherche sémantique:**
- "réseaux de neurones"
- "traitement du langage"
- "vision par ordinateur"
- "apprentissage supervisé vs non supervisé"

**Questions:**
- "Qu'est-ce que le NLP ?"
- "Comment fonctionnent les transformers ?"
- "Quels sont les défis de l'IA ?"
- "Quelles sont les applications du deep learning ?"

**Résumés:**
- "résume l'apprentissage automatique"
- "parle moi des tendances futures de l'IA"

### Après avoir indexé exemple_climat.md

**Recherche sémantique:**
- "causes du réchauffement"
- "solutions climat"
- "énergies renouvelables"
- "adaptation climatique"

**Questions:**
- "Quels sont les principaux gaz à effet de serre ?"
- "Comment réduire mon empreinte carbone ?"
- "Qu'est-ce que l'Accord de Paris ?"
- "Quels sont les impacts du changement climatique ?"

**Résumés:**
- "résume les solutions au changement climatique"
- "quelles actions individuelles pour le climat"

## Vérification du Fonctionnement

### Test API directement

**Recherche:**
```bash
curl -X POST "http://localhost:8000/search" \
  -H "Content-Type: application/json" \
  -d '{"query": "intelligence artificielle", "n_results": 3}'
```

**Statistiques:**
```bash
curl http://localhost:8000/stats
```

**Upload:**
```bash
curl -X POST "http://localhost:8000/upload" \
  -F "file=@data/exemple_ia.md"
```

## Paramètres Ajustables

### Nombre de Résultats
Dans l'interface, sélectionnez : 3, 5, 10 ou 15 résultats

### Taille des Chunks
Dans `document_processor.py`, ligne 91 :
```python
chunk_size: int = 500  # Augmenter pour de plus gros chunks
overlap: int = 50      # Overlap entre chunks
```

### Modèle d'Embeddings
Dans `vector_store.py`, ligne 23 :
```python
# Modèle actuel (multilangue, rapide)
self.model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

# Alternatives possibles:
# Plus précis mais plus lent
# self.model = SentenceTransformer('paraphrase-multilingual-mpnet-base-v2')
# Spécialisé français
# self.model = SentenceTransformer('dangvantuan/sentence-camembert-large')
```

## Résolution de Problèmes

### Erreur "Connection refused"
→ Le serveur backend n'est pas démarré. Lancez `python main.py` dans `backend/`

### Erreur "Module not found"
→ Installez les dépendances : `pip install -r requirements.txt`

### Pas de résultats
→ Vérifiez que des documents sont indexés (voir les statistiques)

### Upload échoue
→ Vérifiez que le format est supporté (PDF, DOCX, TXT, MD)

### Performances lentes
→ Le premier chargement du modèle peut prendre du temps. Ensuite, c'est plus rapide.

## Prochaines Étapes

1. **Indexer vos propres documents**
   - Préparez vos fichiers PDF, DOCX ou TXT
   - Uploadez-les via l'interface

2. **Expérimenter avec les requêtes**
   - Testez différentes formulations
   - Comparez les 3 modes (recherche, résumé, question)

3. **Ajuster les paramètres**
   - Modifiez le chunk_size selon vos besoins
   - Testez différents modèles d'embeddings

4. **Intégrer dans vos projets**
   - Utilisez l'API REST dans vos applications
   - Adaptez le frontend à vos besoins

## Ressources Utiles

- **Documentation FastAPI** : https://fastapi.tiangolo.com
- **ChromaDB Docs** : https://docs.trychroma.com
- **Sentence Transformers** : https://www.sbert.net
- **Modèles Hugging Face** : https://huggingface.co/models

## Support

Pour toute question ou problème, vérifiez :
1. Les logs du serveur backend
2. La console JavaScript du navigateur (F12)
3. Les statistiques de la base de données

---

**Bon développement !** 🚀
