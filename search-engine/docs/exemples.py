"""
Exemples d'utilisation de l'API du Moteur de Recherche Intelligent
"""
import requests
import json
from pathlib import Path


# Configuration
API_URL = "http://localhost:8000"


class SearchEngineClient:
    """Client Python pour l'API du moteur de recherche"""
    
    def __init__(self, base_url: str = API_URL):
        self.base_url = base_url
    
    def search(self, query: str, n_results: int = 5) -> dict:
        """Effectue une recherche sémantique"""
        endpoint = f"{self.base_url}/search"
        data = {"query": query, "n_results": n_results}
        response = requests.post(endpoint, json=data)
        response.raise_for_status()
        return response.json()
    
    def generate_summary(self, query: str, n_results: int = 5) -> dict:
        """Génère un résumé contextuel"""
        endpoint = f"{self.base_url}/summary"
        data = {"query": query, "n_results": n_results}
        response = requests.post(endpoint, json=data)
        response.raise_for_status()
        return response.json()
    
    def ask_question(self, question: str, n_results: int = 5) -> dict:
        """Pose une question et obtient une réponse"""
        endpoint = f"{self.base_url}/question"
        data = {"question": question, "n_results": n_results}
        response = requests.post(endpoint, json=data)
        response.raise_for_status()
        return response.json()
    
    def upload_file(self, file_path: str) -> dict:
        """Upload et indexe un fichier"""
        endpoint = f"{self.base_url}/upload"
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(endpoint, files=files)
            response.raise_for_status()
            return response.json()
    
    def add_text(self, text: str, metadata: dict = None) -> dict:
        """Ajoute du texte directement"""
        endpoint = f"{self.base_url}/add-text"
        data = {"text": text}
        if metadata:
            data["metadata"] = metadata
        response = requests.post(endpoint, json=data)
        response.raise_for_status()
        return response.json()
    
    def get_stats(self) -> dict:
        """Récupère les statistiques"""
        endpoint = f"{self.base_url}/stats"
        response = requests.get(endpoint)
        response.raise_for_status()
        return response.json()
    
    def clear_database(self) -> dict:
        """Vide la base de données"""
        endpoint = f"{self.base_url}/clear"
        response = requests.delete(endpoint)
        response.raise_for_status()
        return response.json()


def exemple_1_recherche_simple():
    """Exemple 1: Recherche simple"""
    print("\n=== Exemple 1: Recherche Simple ===\n")
    
    client = SearchEngineClient()
    
    # Effectuer une recherche
    results = client.search("intelligence artificielle", n_results=3)
    
    print(f"Requête: {results['query']}")
    print(f"Résultats trouvés: {results['total_results']}\n")
    
    for result in results['results']:
        print(f"Rang #{result['rank']} - Pertinence: {result['relevance_score']:.2%}")
        print(f"Texte: {result['text'][:150]}...\n")


def exemple_2_generation_resume():
    """Exemple 2: Génération de résumé"""
    print("\n=== Exemple 2: Génération de Résumé ===\n")
    
    client = SearchEngineClient()
    
    # Générer un résumé
    summary = client.generate_summary("apprentissage automatique", n_results=3)
    
    print(f"Requête: {summary['query']}")
    print(f"\n{summary['summary']}\n")
    
    print(f"Basé sur {summary['total_sources']} source(s)")


def exemple_3_question_reponse():
    """Exemple 3: Question-Réponse"""
    print("\n=== Exemple 3: Question-Réponse ===\n")
    
    client = SearchEngineClient()
    
    # Poser une question
    answer = client.ask_question("Qu'est-ce que le deep learning ?", n_results=5)
    
    print(f"Question: {answer['question']}")
    print(f"Confiance: {answer['confidence']:.2%}\n")
    print(f"Réponse:\n{answer['answer']}\n")
    
    print(f"Sources utilisées: {len(answer['sources'])}")


def exemple_4_upload_fichier():
    """Exemple 4: Upload de fichier"""
    print("\n=== Exemple 4: Upload de Fichier ===\n")
    
    client = SearchEngineClient()
    
    # Spécifier le chemin du fichier
    file_path = "../data/exemple_ia.md"
    
    if Path(file_path).exists():
        result = client.upload_file(file_path)
        
        print(f"✓ {result['message']}")
        print(f"  Chunks créés: {result['chunks_created']}")
        print(f"  Caractères: {result['total_characters']}")
    else:
        print(f"Fichier non trouvé: {file_path}")


def exemple_5_ajout_texte():
    """Exemple 5: Ajout de texte direct"""
    print("\n=== Exemple 5: Ajout de Texte ===\n")
    
    client = SearchEngineClient()
    
    texte = """
    Le traitement du langage naturel (NLP) est une branche de l'intelligence artificielle
    qui aide les ordinateurs à comprendre, interpréter et manipuler le langage humain.
    Les applications incluent la traduction automatique, l'analyse de sentiments,
    les chatbots et les assistants vocaux.
    """
    
    metadata = {
        "topic": "NLP",
        "author": "Exemple",
        "date": "2025-11-18"
    }
    
    result = client.add_text(texte, metadata)
    
    print(f"✓ {result['message']}")
    print(f"  Chunks créés: {result['chunks_created']}")


def exemple_6_workflow_complet():
    """Exemple 6: Workflow complet"""
    print("\n=== Exemple 6: Workflow Complet ===\n")
    
    client = SearchEngineClient()
    
    # 1. Vérifier les stats
    stats = client.get_stats()
    print(f"1. Documents indexés: {stats['total_documents']}\n")
    
    # 2. Ajouter du contenu
    texte = """
    Python est un langage de programmation de haut niveau, interprété et multi-paradigme.
    Il est largement utilisé pour le développement web, l'analyse de données,
    l'intelligence artificielle et l'automatisation. Sa syntaxe claire et lisible
    en fait un excellent choix pour les débutants et les experts.
    """
    
    print("2. Ajout de nouveau contenu...")
    client.add_text(texte, {"topic": "Python"})
    print("   ✓ Contenu ajouté\n")
    
    # 3. Effectuer une recherche
    print("3. Recherche sur 'python programmation'...")
    results = client.search("python programmation", n_results=2)
    print(f"   Trouvé {results['total_results']} résultat(s)\n")
    
    # 4. Poser une question
    print("4. Question: 'Pour quoi utilise-t-on Python ?'")
    answer = client.ask_question("Pour quoi utilise-t-on Python ?")
    print(f"   Confiance: {answer['confidence']:.2%}")
    print(f"   Réponse: {answer['answer'][:200]}...\n")
    
    # 5. Stats finales
    stats = client.get_stats()
    print(f"5. Documents indexés (final): {stats['total_documents']}")


def exemple_7_recherche_batch():
    """Exemple 7: Recherches multiples (batch)"""
    print("\n=== Exemple 7: Recherches Multiples ===\n")
    
    client = SearchEngineClient()
    
    queries = [
        "réseaux de neurones",
        "apprentissage supervisé",
        "vision par ordinateur",
        "traitement du langage"
    ]
    
    for i, query in enumerate(queries, 1):
        print(f"{i}. Recherche: '{query}'")
        results = client.search(query, n_results=1)
        
        if results['results']:
            best = results['results'][0]
            print(f"   Meilleur résultat (pertinence: {best['relevance_score']:.2%}):")
            print(f"   {best['text'][:100]}...\n")
        else:
            print(f"   Aucun résultat\n")


def exemple_8_analyse_pertinence():
    """Exemple 8: Analyse des scores de pertinence"""
    print("\n=== Exemple 8: Analyse de Pertinence ===\n")
    
    client = SearchEngineClient()
    
    query = "machine learning"
    results = client.search(query, n_results=5)
    
    print(f"Analyse pour: '{query}'\n")
    print("Rang | Pertinence | Aperçu")
    print("-" * 70)
    
    for result in results['results']:
        apercu = result['text'][:50].replace('\n', ' ')
        print(f"  #{result['rank']}  | {result['relevance_score']:6.2%}    | {apercu}...")
    
    # Calculer la moyenne
    if results['results']:
        avg_score = sum(r['relevance_score'] for r in results['results']) / len(results['results'])
        print(f"\nScore moyen de pertinence: {avg_score:.2%}")


def exemple_9_gestion_erreurs():
    """Exemple 9: Gestion des erreurs"""
    print("\n=== Exemple 9: Gestion des Erreurs ===\n")
    
    client = SearchEngineClient()
    
    # Test 1: Recherche vide
    try:
        print("Test 1: Recherche avec requête vide...")
        results = client.search("")
    except requests.exceptions.HTTPError as e:
        print(f"   ✓ Erreur capturée: {e.response.status_code}\n")
    
    # Test 2: Upload fichier inexistant
    try:
        print("Test 2: Upload fichier inexistant...")
        client.upload_file("fichier_inexistant.pdf")
    except FileNotFoundError:
        print(f"   ✓ Erreur capturée: Fichier non trouvé\n")
    
    # Test 3: Serveur non disponible
    try:
        print("Test 3: Connexion à un serveur invalide...")
        bad_client = SearchEngineClient("http://localhost:9999")
        bad_client.get_stats()
    except requests.exceptions.ConnectionError:
        print(f"   ✓ Erreur capturée: Connexion refusée\n")


def exemple_10_statistiques():
    """Exemple 10: Afficher les statistiques détaillées"""
    print("\n=== Exemple 10: Statistiques Détaillées ===\n")
    
    client = SearchEngineClient()
    
    stats = client.get_stats()
    
    print("Informations de la base de données:")
    print(f"  Collection: {stats['collection_name']}")
    print(f"  Documents: {stats['total_documents']}")
    print(f"\nFormats supportés:")
    for fmt in stats['supported_formats']:
        print(f"  - {fmt}")


if __name__ == "__main__":
    print("=" * 70)
    print("  Exemples d'Utilisation du Moteur de Recherche Intelligent")
    print("=" * 70)
    
    # Vérifier que le serveur est disponible
    try:
        client = SearchEngineClient()
        client.get_stats()
        print("\n✓ Serveur accessible\n")
    except requests.exceptions.ConnectionError:
        print("\n❌ Erreur: Le serveur n'est pas accessible.")
        print("   Assurez-vous que le backend est démarré (python backend/main.py)\n")
        exit(1)
    
    # Menu interactif
    while True:
        print("\nChoisissez un exemple à exécuter:")
        print("  1. Recherche simple")
        print("  2. Génération de résumé")
        print("  3. Question-Réponse")
        print("  4. Upload de fichier")
        print("  5. Ajout de texte")
        print("  6. Workflow complet")
        print("  7. Recherches multiples")
        print("  8. Analyse de pertinence")
        print("  9. Gestion des erreurs")
        print(" 10. Statistiques")
        print("  0. Quitter")
        
        choice = input("\nVotre choix (0-10): ").strip()
        
        if choice == "0":
            print("\nAu revoir !")
            break
        elif choice == "1":
            exemple_1_recherche_simple()
        elif choice == "2":
            exemple_2_generation_resume()
        elif choice == "3":
            exemple_3_question_reponse()
        elif choice == "4":
            exemple_4_upload_fichier()
        elif choice == "5":
            exemple_5_ajout_texte()
        elif choice == "6":
            exemple_6_workflow_complet()
        elif choice == "7":
            exemple_7_recherche_batch()
        elif choice == "8":
            exemple_8_analyse_pertinence()
        elif choice == "9":
            exemple_9_gestion_erreurs()
        elif choice == "10":
            exemple_10_statistiques()
        else:
            print("\nChoix invalide. Veuillez entrer un nombre entre 0 et 10.")
        
        input("\nAppuyez sur Entrée pour continuer...")
