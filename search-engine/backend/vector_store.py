"""
Vector Store Manager - Gestion de la base de données vectorielle
"""
import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Any
import uuid
import os


class VectorStore:
    def __init__(self, persist_directory: str = "./chroma_db"):
        """Initialise le vector store avec ChromaDB"""
        self.persist_directory = persist_directory
        os.makedirs(persist_directory, exist_ok=True)
        
        # Initialiser ChromaDB
        self.client = chromadb.PersistentClient(path=persist_directory)
        
        # Créer ou récupérer la collection
        self.collection = self.client.get_or_create_collection(
            name="documents",
            metadata={"hnsw:space": "cosine"}
        )
        
        # Charger le modèle d'embeddings (multilangue)
        print("Chargement du modèle d'embeddings...")
        self.model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
        print("Modèle chargé avec succès!")
    
    def add_documents(self, texts: List[str], metadatas: List[Dict[str, Any]] = None) -> List[str]:
        """Ajoute des documents au vector store"""
        if not texts:
            return []
        
        # Générer des embeddings
        embeddings = self.model.encode(texts).tolist()
        
        # Générer des IDs uniques
        ids = [str(uuid.uuid4()) for _ in texts]
        
        # Préparer les métadonnées
        if metadatas is None:
            metadatas = [{"index": i} for i in range(len(texts))]
        
        # Ajouter à la collection
        self.collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
        
        return ids
    
    def search(self, query: str, n_results: int = 5) -> Dict[str, Any]:
        """Recherche sémantique dans le vector store"""
        # Générer l'embedding de la requête
        query_embedding = self.model.encode([query]).tolist()
        
        # Rechercher dans la collection
        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=n_results
        )
        
        return {
            "documents": results["documents"][0] if results["documents"] else [],
            "metadatas": results["metadatas"][0] if results["metadatas"] else [],
            "distances": results["distances"][0] if results["distances"] else [],
            "ids": results["ids"][0] if results["ids"] else []
        }
    
    def get_collection_stats(self) -> Dict[str, Any]:
        """Retourne les statistiques de la collection"""
        count = self.collection.count()
        return {
            "total_documents": count,
            "collection_name": self.collection.name
        }
    
    def clear_collection(self):
        """Vide la collection"""
        # Supprimer et recréer la collection
        self.client.delete_collection(name="documents")
        self.collection = self.client.get_or_create_collection(
            name="documents",
            metadata={"hnsw:space": "cosine"}
        )
