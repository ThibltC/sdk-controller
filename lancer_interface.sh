#!/bin/bash
# Script de lancement rapide pour l'interface PS5 Controller SDK

# Tk fourni par macOS : avertissement de dépréciation (Apple recommande cette variable)
export TK_SILENCE_DEPRECATION=1

echo "🎮 Lancement de l'Interface PS5 Controller SDK..."
echo ""

# Vérifie si le venv existe
if [ -d "venv" ]; then
    echo "✅ Environnement virtuel détecté"
    # Utilise pythonw si disponible (meilleur pour GUI sur macOS)
    if [ -f "venv/bin/pythonw" ]; then
        echo "🖥️  Utilisation de pythonw pour GUI..."
        venv/bin/pythonw interface.py
    else
        echo "🖥️  Utilisation de python3..."
        venv/bin/python3 interface.py
    fi
else
    echo "⚠️  Environnement virtuel non trouvé"
    echo "Installation des dépendances..."
    python3 -m venv venv
    venv/bin/pip install pygame
    echo "✅ Installation terminée"
    if [ -f "venv/bin/pythonw" ]; then
        venv/bin/pythonw interface.py
    else
        venv/bin/python3 interface.py
    fi
fi

echo ""
echo "👋 Au revoir!"
