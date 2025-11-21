#!/bin/bash

# Script de démarrage pour le Moteur de Recherche Intelligent

echo "================================================"
echo "   Moteur de Recherche Intelligent"
echo "   Démarrage du serveur..."
echo "================================================"
echo ""

# Vérifier que nous sommes dans le bon répertoire
if [ ! -f "backend/main.py" ]; then
    echo "❌ Erreur: Ce script doit être exécuté depuis le répertoire search-engine"
    exit 1
fi

# Vérifier Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 n'est pas installé"
    exit 1
fi

echo "✓ Python trouvé: $(python3 --version)"
echo ""

# Vérifier les dépendances
echo "📦 Vérification des dépendances..."
cd backend

if [ ! -d ".venv" ]; then
    echo "Création de l'environnement virtuel..."
    python3 -m venv .venv
fi

source .venv/bin/activate

echo "Installation des dépendances..."
pip install -q -r requirements.txt

echo "✓ Dépendances installées"
echo ""

# Démarrer le serveur
echo "🚀 Démarrage du serveur FastAPI..."
echo ""
echo "================================================"
echo "   Serveur API: http://localhost:8000"
echo "   Documentation: http://localhost:8000/docs"
echo "================================================"
echo ""
echo "Pour accéder à l'interface web:"
echo "  1. Ouvrez un autre terminal"
echo "  2. cd frontend"
echo "  3. Ouvrez index.html dans votre navigateur"
echo "     ou lancez: python3 -m http.server 3000"
echo ""
echo "Appuyez sur Ctrl+C pour arrêter le serveur"
echo ""

python main.py
