"""
FastAPI Backend pour le Moteur de Recherche Intelligent
"""
from fastapi import FastAPI, UploadFile, File, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional
import os
import shutil
from pathlib import Path

from vector_store import VectorStore
from rag_engine import RAGEngine
from document_processor import DocumentProcessor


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

# Initialisation des composants
UPLOAD_DIR = Path("./uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

vector_store = VectorStore(persist_directory="./chroma_db")
rag_engine = RAGEngine(vector_store)
doc_processor = DocumentProcessor()


@app.get("/")
async def root():
    """Point d'entrée de l'API"""
    return {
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


@app.post("/search")
async def search(query: SearchQuery):
    """Recherche sémantique dans les documents"""
    try:
        results = vector_store.search(query.query, query.n_results)
        
        formatted_results = []
        for i, doc in enumerate(results["documents"]):
            formatted_results.append({
                "rank": i + 1,
                "text": doc,
                "metadata": results["metadatas"][i] if i < len(results["metadatas"]) else {},
                "relevance_score": 1 - results["distances"][i] if i < len(results["distances"]) else 0,
                "id": results["ids"][i] if i < len(results["ids"]) else ""
            })
        
        return {
            "success": True,
            "query": query.query,
            "results": formatted_results,
            "total_results": len(formatted_results)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la recherche: {str(e)}")


@app.post("/summary")
async def generate_summary(query: SearchQuery):
    """Génère un résumé contextuel basé sur la recherche"""
    try:
        summary_data = rag_engine.generate_summary(query.query, query.n_results)
        
        return {
            "success": True,
            **summary_data
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la génération du résumé: {str(e)}")


@app.post("/question")
async def answer_question(request: QuestionRequest):
    """Répond à une question en utilisant RAG"""
    try:
        answer_data = rag_engine.answer_question(request.question, request.n_results)
        
        return {
            "success": True,
            **answer_data
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors du traitement de la question: {str(e)}")


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    """Upload et indexe un document"""
    try:
        # Vérifier le format
        file_extension = Path(file.filename).suffix.lower()
        if file_extension not in DocumentProcessor.SUPPORTED_FORMATS:
            raise HTTPException(
                status_code=400,
                detail=f"Format non supporté. Formats acceptés: {', '.join(DocumentProcessor.SUPPORTED_FORMATS)}"
            )
        
        # Sauvegarder le fichier
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Traiter le document
        result = doc_processor.process_file(str(file_path))
        
        if not result["success"]:
            raise HTTPException(status_code=400, detail=result["error"])
        
        # Découper en chunks
        chunks = doc_processor.chunk_text(result["text"])
        
        # Ajouter les métadonnées
        metadatas = [{
            **result["metadata"],
            "chunk_index": i,
            "total_chunks": len(chunks)
        } for i in range(len(chunks))]
        
        # Indexer dans le vector store
        ids = vector_store.add_documents(chunks, metadatas)
        
        return {
            "success": True,
            "message": f"Document '{file.filename}' indexé avec succès",
            "filename": file.filename,
            "chunks_created": len(chunks),
            "total_characters": len(result["text"])
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de l'upload: {str(e)}")


@app.post("/add-text")
async def add_text(request: AddTextRequest):
    """Ajoute du texte directement à l'index"""
    try:
        # Découper en chunks si nécessaire
        chunks = doc_processor.chunk_text(request.text)
        
        # Préparer les métadonnées
        metadatas = [{
            **(request.metadata or {}),
            "chunk_index": i,
            "total_chunks": len(chunks),
            "source": "direct_input"
        } for i in range(len(chunks))]
        
        # Indexer
        ids = vector_store.add_documents(chunks, metadatas)
        
        return {
            "success": True,
            "message": "Texte indexé avec succès",
            "chunks_created": len(chunks),
            "total_characters": len(request.text)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de l'indexation: {str(e)}")


@app.get("/stats")
async def get_stats():
    """Retourne les statistiques de la base de données"""
    try:
        stats = vector_store.get_collection_stats()
        
        return {
            "success": True,
            **stats,
            "supported_formats": DocumentProcessor.SUPPORTED_FORMATS
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors de la récupération des stats: {str(e)}")


@app.delete("/clear")
async def clear_database():
    """Vide la base de données"""
    try:
        vector_store.clear_collection()
        
        return {
            "success": True,
            "message": "Base de données vidée avec succès"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lors du nettoyage: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
