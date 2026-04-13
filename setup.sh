#!/bin/bash

# Script de démarrage rapide pour le SDK PS5 Controller

echo "🎮 SDK Manette PS5 - Installation"
echo "================================="
echo ""

# Vérifie si l'environnement virtuel existe
if [ ! -d "venv" ]; then
    echo "📦 Création de l'environnement virtuel..."
    python3 -m venv venv
    
    if [ $? -ne 0 ]; then
        echo "❌ Erreur lors de la création de l'environnement virtuel"
        exit 1
    fi
fi

echo "🔧 Activation de l'environnement virtuel..."
source venv/bin/activate

echo "📥 Installation des dépendances..."
pip install -q pygame

if [ $? -ne 0 ]; then
    echo "❌ Erreur lors de l'installation des dépendances"
    exit 1
fi

echo ""
echo "✅ Installation terminée!"
echo ""
echo "Pour utiliser le SDK:"
echo "  1. Activez l'environnement: source venv/bin/activate"
echo "  2. Connectez votre manette PS5"
echo "  3. Lancez un exemple:"
echo "     - python3 example_basic.py   (test complet)"
echo "     - python3 example_simple.py  (exemple simple)"
echo "     - python3 example_game.py    (mini-jeu)"
echo ""
echo "📖 Consultez README.md pour plus d'informations"
echo ""
