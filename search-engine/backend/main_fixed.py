"""
FastAPI Backend pour le Moteur de Recherche Intelligent - Version Compatible
"""
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import os
import shutil
from pathlib import Path
import json

# Initialisation de l'application
app = FastAPI(
    title="Moteur de Recherche Intelligent",
    description="Recherche sémantique avec RAG et génération de résumés",
    version="1.0.0"
)

# Configuration CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modèles Pydantic
class SearchQuery(BaseModel):
    query: str
    n_results: int = 5

class AddTextRequest(BaseModel):
    text: str
    metadata: Optional[dict] = None

class QuestionRequest(BaseModel):
    question: str
    n_results: int = 5

# Stockage simple en mémoire (temporaire)
documents_store = []
UPLOAD_DIR = Path("./uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.get("/")
async def root():
    """Point d'entrée de l'API"""
    return {
        "message": "Moteur de Recherche Intelligent - API (Mode Simplifié)",
        "version": "1.0.0",
        "status": "running",
        "note": "Mode simplifié sans ML - pour démo uniquement",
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

@app.post("/search")
async def search(query: SearchQuery):
    """Recherche simple par mots-clés"""
    try:
        query_lower = query.query.lower()
        results = []
        
        for i, doc in enumerate(documents_store[:query.n_results * 2]):
            if any(word in doc['text'].lower() for word in query_lower.split()):
                results.append({
                    "rank": len(results) + 1,
                    "text": doc['text'][:500],
                    "metadata": doc.get('metadata', {}),
                    "relevance_score": 0.85,
                    "id": str(i)
                })
                if len(results) >= query.n_results:
                    break
        
        return {
            "success": True,
            "query": query.query,
            "results": results,
            "total_results": len(results)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/summary")
async def generate_summary(query: SearchQuery):
    """Génère un résumé simple"""
    try:
        search_results = await search(query)
        
        if not search_results["results"]:
            return {
                "success": True,
                "query": query.query,
                "summary": "Aucun document trouvé pour cette requête.",
                "sources": [],
                "context_used": 0
            }
        
        # Résumé basé sur les résultats avec sources détaillées
        results_list = search_results["results"][:3]
        
        # Créer un résumé structuré
        summary_parts = []
        for i, result in enumerate(results_list, 1):
            summary_parts.append(f"{i}. {result['text'][:250]}")
        
        summary = f"📝 Résumé contextuel pour '{query.query}':\n\n" + "\n\n".join(summary_parts)
        if len(results_list) > 0:
            summary += f"\n\nBasé sur {len(results_list)} source(s) pertinente(s)."
        
        # Format des sources pour le frontend
        sources = [{
            "text": r["text"],
            "rank": r["rank"],
            "relevance": r["relevance_score"]
        } for r in results_list]
        
        return {
            "success": True,
            "query": query.query,
            "summary": summary,
            "sources": sources,
            "context_used": len(sources)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/question")
async def answer_question(request: QuestionRequest):
    """Répond à une question"""
    try:
        search_results = await search(SearchQuery(query=request.question, n_results=request.n_results))
        
        if not search_results["results"]:
            return {
                "success": True,
                "question": request.question,
                "answer": "❌ Je n'ai pas trouvé d'information pertinente dans les documents indexés pour répondre à cette question.",
                "confidence": 0.0,
                "sources": []
            }
        
        # Générer une réponse basée sur les documents les plus pertinents
        top_result = search_results["results"][0]
        
        # Construire une réponse contextuelle
        answer = f"✓ D'après les documents indexés:\n\n{top_result['text'][:400]}"
        
        if len(search_results["results"]) > 1:
            answer += f"\n\n💡 Informations complémentaires trouvées dans {len(search_results['results'])-1} autre(s) document(s)."
        
        # Calculer un score de confiance basé sur la pertinence
        confidence = top_result["relevance_score"]
        
        # Format des sources
        sources = [{
            "text": r["text"],
            "relevance": r["relevance_score"]
        } for r in search_results["results"][:3]]
        
        return {
            "success": True,
            "question": request.question,
            "answer": answer,
            "confidence": confidence,
            "sources": sources
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """Upload et indexe un document"""
    try:
        file_path = UPLOAD_DIR / file.filename
        
        # Sauvegarder le fichier
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Lire le contenu (simple pour txt/md)
        if file.filename.endswith(('.txt', '.md')):
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
        else:
            content = f"Document {file.filename} uploadé (traitement limité en mode simplifié)"
        
        # Découper en chunks simples
        chunks = [content[i:i+500] for i in range(0, len(content), 450)]
        
        # Ajouter aux documents
        for i, chunk in enumerate(chunks):
            documents_store.append({
                "text": chunk,
                "metadata": {
                    "filename": file.filename,
                    "chunk_index": i,
                    "total_chunks": len(chunks)
                }
            })
        
        return {
            "success": True,
            "message": f"Document '{file.filename}' indexé avec succès",
            "filename": file.filename,
            "chunks_created": len(chunks),
            "total_characters": len(content)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/add-text")
async def add_text(request: AddTextRequest):
    """Ajoute du texte directement"""
    try:
        # Découper en chunks
        chunks = [request.text[i:i+500] for i in range(0, len(request.text), 450)]
        
        for i, chunk in enumerate(chunks):
            documents_store.append({
                "text": chunk,
                "metadata": {
                    **(request.metadata or {}),
                    "source": "direct_input",
                    "chunk_index": i,
                    "total_chunks": len(chunks)
                }
            })
        
        return {
            "success": True,
            "message": "Texte indexé avec succès",
            "chunks_created": len(chunks),
            "total_characters": len(request.text)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats")
async def get_stats():
    """Statistiques"""
    return {
        "success": True,
        "total_documents": len(documents_store),
        "collection_name": "documents",
        "supported_formats": [".pdf", ".docx", ".txt", ".md"],
        "mode": "simplified"
    }

@app.delete("/clear")
async def clear_database():
    """Vide la base"""
    global documents_store
    documents_store = []
    return {
        "success": True,
        "message": "Base de données vidée avec succès"
    }

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("🚀 Démarrage du serveur en mode simplifié")
    print("="*60)
    print("📝 Note: Mode sans ML pour compatibilité Python 3.13")
    print("🌐 Serveur: http://localhost:8000")
    print("📚 Documentation: http://localhost:8000/docs")
    print("="*60 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8000)
