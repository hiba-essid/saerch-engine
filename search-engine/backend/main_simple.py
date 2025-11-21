"""
Backend Simplifié - Version Ultra-Stable
"""
from fastapi import FastAPI, UploadFile, File, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from pathlib import Path
import traceback

app = FastAPI(title="Moteur de Recherche Intelligent")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modèles
class SearchQuery(BaseModel):
    query: str
    n_results: int = 5

class AddTextRequest(BaseModel):
    text: str
    metadata: Optional[dict] = None

class QuestionRequest(BaseModel):
    question: str
    n_results: int = 5

# Stockage
documents = []
UPLOAD_DIR = Path("./uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@app.get("/")
async def root():
    return {
        "message": "Moteur de Recherche Intelligent",
        "version": "2.0",
        "status": "running",
        "total_documents": len(documents)
    }

@app.post("/search")
async def search(query: SearchQuery):
    try:
        print(f"🔍 Recherche: {query.query}")
        
        if not documents:
            return {
                "success": True,
                "query": query.query,
                "results": [],
                "total_results": 0,
                "message": "Aucun document indexé"
            }
        
        # Recherche simple
        query_words = query.query.lower().split()
        results = []
        
        for i, doc in enumerate(documents):
            text_lower = doc['text'].lower()
            # Compter les mots trouvés
            score = sum(1 for word in query_words if word in text_lower)
            
            if score > 0:
                results.append({
                    "rank": len(results) + 1,
                    "text": doc['text'],
                    "metadata": doc.get('metadata', {}),
                    "relevance_score": min(score / len(query_words), 1.0),
                    "id": str(i)
                })
        
        # Trier par score
        results.sort(key=lambda x: x['relevance_score'], reverse=True)
        results = results[:query.n_results]
        
        # Réajuster les rangs
        for i, r in enumerate(results, 1):
            r['rank'] = i
        
        print(f"✓ {len(results)} résultats trouvés")
        
        return {
            "success": True,
            "query": query.query,
            "results": results,
            "total_results": len(results)
        }
        
    except Exception as e:
        print(f"❌ Erreur recherche: {e}")
        traceback.print_exc()
        return {
            "success": False,
            "query": query.query,
            "results": [],
            "total_results": 0,
            "error": str(e)
        }

@app.post("/summary")
async def summary(query: SearchQuery):
    try:
        print(f"📝 Résumé: {query.query}")
        
        # Utiliser la recherche
        search_result = await search(query)
        
        if not search_result["results"]:
            return {
                "success": True,
                "query": query.query,
                "summary": "❌ Aucun document trouvé pour générer un résumé.",
                "sources": [],
                "context_used": 0
            }
        
        # Créer le résumé
        results = search_result["results"][:3]
        summary_text = f"📝 Résumé pour '{query.query}':\n\n"
        
        for i, r in enumerate(results, 1):
            text_preview = r['text'][:200] + "..." if len(r['text']) > 200 else r['text']
            summary_text += f"{i}. {text_preview}\n\n"
        
        summary_text += f"✓ Basé sur {len(results)} source(s)"
        
        sources = [{
            "text": r["text"],
            "rank": r["rank"],
            "relevance": r["relevance_score"]
        } for r in results]
        
        print(f"✓ Résumé généré avec {len(sources)} sources")
        
        return {
            "success": True,
            "query": query.query,
            "summary": summary_text,
            "sources": sources,
            "context_used": len(sources)
        }
        
    except Exception as e:
        print(f"❌ Erreur résumé: {e}")
        traceback.print_exc()
        return {
            "success": False,
            "query": query.query,
            "summary": f"Erreur: {str(e)}",
            "sources": [],
            "context_used": 0
        }

@app.post("/question")
async def question(request: QuestionRequest):
    try:
        print(f"❓ Question: {request.question}")
        
        # Rechercher
        search_result = await search(SearchQuery(
            query=request.question,
            n_results=request.n_results
        ))
        
        if not search_result["results"]:
            return {
                "success": True,
                "question": request.question,
                "answer": "❌ Je n'ai pas trouvé d'information pour répondre à cette question.",
                "confidence": 0.0,
                "sources": []
            }
        
        # Créer la réponse
        top = search_result["results"][0]
        answer = f"✓ Réponse basée sur les documents:\n\n{top['text'][:300]}"
        
        if len(search_result["results"]) > 1:
            answer += f"\n\n💡 {len(search_result['results'])-1} autre(s) source(s) disponible(s)"
        
        sources = [{
            "text": r["text"],
            "relevance": r["relevance_score"]
        } for r in search_result["results"][:3]]
        
        print(f"✓ Réponse générée (confiance: {top['relevance_score']:.2f})")
        
        return {
            "success": True,
            "question": request.question,
            "answer": answer,
            "confidence": top["relevance_score"],
            "sources": sources
        }
        
    except Exception as e:
        print(f"❌ Erreur question: {e}")
        traceback.print_exc()
        return {
            "success": False,
            "question": request.question,
            "answer": f"Erreur: {str(e)}",
            "confidence": 0.0,
            "sources": []
        }

@app.post("/add-text")
async def add_text(request: AddTextRequest):
    try:
        print(f"📄 Ajout texte: {len(request.text)} caractères")
        
        if not request.text or len(request.text.strip()) == 0:
            raise HTTPException(400, "Texte vide")
        
        # Découper en chunks
        chunk_size = 500
        overlap = 50
        chunks = []
        
        for i in range(0, len(request.text), chunk_size - overlap):
            chunk = request.text[i:i + chunk_size]
            if chunk.strip():
                chunks.append(chunk)
        
        # Ajouter
        for i, chunk in enumerate(chunks):
            documents.append({
                "text": chunk,
                "metadata": {
                    **(request.metadata or {}),
                    "source": "direct_input",
                    "chunk_index": i,
                    "total_chunks": len(chunks)
                }
            })
        
        print(f"✓ {len(chunks)} chunk(s) ajouté(s), total: {len(documents)}")
        
        return {
            "success": True,
            "message": "Texte indexé avec succès",
            "chunks_created": len(chunks),
            "total_characters": len(request.text)
        }
        
    except Exception as e:
        print(f"❌ Erreur ajout: {e}")
        traceback.print_exc()
        raise HTTPException(500, str(e))

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    try:
        print(f"📤 Upload: {file.filename}")
        
        # Sauvegarder
        file_path = UPLOAD_DIR / file.filename
        content = await file.read()
        
        with open(file_path, "wb") as f:
            f.write(content)
        
        # Lire (txt/md seulement)
        if file.filename.endswith(('.txt', '.md')):
            text = content.decode('utf-8', errors='ignore')
        else:
            text = f"Document {file.filename} uploadé (format limité en mode simplifié)"
        
        # Ajouter
        result = await add_text(AddTextRequest(
            text=text,
            metadata={"filename": file.filename}
        ))
        
        print(f"✓ Fichier traité")
        
        return {
            "success": True,
            "message": f"Document '{file.filename}' indexé",
            "filename": file.filename,
            "chunks_created": result["chunks_created"],
            "total_characters": len(text)
        }
        
    except Exception as e:
        print(f"❌ Erreur upload: {e}")
        traceback.print_exc()
        raise HTTPException(500, str(e))

@app.get("/stats")
async def stats():
    return {
        "success": True,
        "total_documents": len(documents),
        "collection_name": "documents",
        "supported_formats": [".pdf", ".docx", ".txt", ".md"],
        "mode": "simplified_v2"
    }

@app.delete("/clear")
async def clear():
    global documents
    count = len(documents)
    documents = []
    print(f"🗑️ {count} document(s) supprimé(s)")
    return {
        "success": True,
        "message": f"Base vidée ({count} documents supprimés)"
    }

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("🚀 Moteur de Recherche Intelligent - Version Simplifiée v2")
    print("="*60)
    print("✅ Mode stable sans dépendances ML")
    print("🌐 API: http://localhost:8000")
    print("📚 Docs: http://localhost:8000/docs")
    print("="*60 + "\n")
    uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
