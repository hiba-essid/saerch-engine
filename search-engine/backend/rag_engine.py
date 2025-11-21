"""
RAG Engine - Retrieval Augmented Generation
Génère des résumés et réponses contextuelles basés sur la recherche sémantique
"""
from typing import List, Dict, Any
from vector_store import VectorStore


class RAGEngine:
    def __init__(self, vector_store: VectorStore):
        """Initialise le moteur RAG"""
        self.vector_store = vector_store
    
    def retrieve_context(self, query: str, n_results: int = 5) -> List[Dict[str, Any]]:
        """Récupère le contexte pertinent pour une requête"""
        results = self.vector_store.search(query, n_results)
        
        context_items = []
        for i, doc in enumerate(results["documents"]):
            context_items.append({
                "text": doc,
                "metadata": results["metadatas"][i] if i < len(results["metadatas"]) else {},
                "relevance_score": 1 - results["distances"][i] if i < len(results["distances"]) else 0,
                "id": results["ids"][i] if i < len(results["ids"]) else ""
            })
        
        return context_items
    
    def generate_summary(self, query: str, n_results: int = 5) -> Dict[str, Any]:
        """Génère un résumé contextuel basé sur la recherche"""
        # Récupérer le contexte
        context_items = self.retrieve_context(query, n_results)
        
        if not context_items:
            return {
                "query": query,
                "summary": "Aucun document pertinent trouvé pour cette requête.",
                "sources": [],
                "total_sources": 0
            }
        
        # Générer un résumé basé sur les documents récupérés
        summary_parts = []
        sources = []
        
        for i, item in enumerate(context_items[:3], 1):  # Top 3 résultats
            relevance = item["relevance_score"]
            text = item["text"]
            
            # Extraire un aperçu du document
            preview = text[:200] + "..." if len(text) > 200 else text
            
            summary_parts.append(f"[Source {i}] (Pertinence: {relevance:.2%})\n{preview}")
            
            sources.append({
                "rank": i,
                "text": text,
                "preview": preview,
                "relevance": relevance,
                "metadata": item["metadata"]
            })
        
        # Construire le résumé final
        summary = f"Résumé contextuel pour la requête: '{query}'\n\n"
        summary += "Documents les plus pertinents:\n\n"
        summary += "\n\n".join(summary_parts)
        summary += f"\n\n{len(context_items)} document(s) pertinent(s) trouvé(s) au total."
        
        return {
            "query": query,
            "summary": summary,
            "sources": sources,
            "total_sources": len(context_items),
            "all_context": context_items
        }
    
    def answer_question(self, question: str, n_results: int = 5) -> Dict[str, Any]:
        """Répond à une question en utilisant le contexte récupéré"""
        # Récupérer le contexte
        context_items = self.retrieve_context(question, n_results)
        
        if not context_items:
            return {
                "question": question,
                "answer": "Je n'ai pas trouvé d'informations pertinentes pour répondre à cette question.",
                "confidence": 0.0,
                "sources": []
            }
        
        # Analyser le contexte pour générer une réponse
        best_match = context_items[0]
        confidence = best_match["relevance_score"]
        
        # Générer une réponse basée sur le meilleur match
        answer_parts = []
        
        if confidence > 0.7:
            answer_parts.append(f"Basé sur les documents disponibles, voici ce que j'ai trouvé:")
            answer_parts.append(f"\n{best_match['text'][:500]}...")
        elif confidence > 0.5:
            answer_parts.append(f"J'ai trouvé des informations potentiellement pertinentes:")
            answer_parts.append(f"\n{best_match['text'][:500]}...")
        else:
            answer_parts.append(f"Les informations disponibles ont une pertinence limitée, mais voici ce que j'ai trouvé:")
            answer_parts.append(f"\n{best_match['text'][:300]}...")
        
        # Ajouter les sources supplémentaires
        if len(context_items) > 1:
            answer_parts.append(f"\n\n{len(context_items) - 1} autre(s) source(s) pertinente(s) disponible(s).")
        
        return {
            "question": question,
            "answer": "".join(answer_parts),
            "confidence": confidence,
            "sources": [{
                "text": item["text"],
                "relevance": item["relevance_score"],
                "metadata": item["metadata"]
            } for item in context_items]
        }
