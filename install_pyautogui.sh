#!/bin/bash
# Installation de PyAutoGUI pour l'injection d'inputs

echo "🎮 Installation de PyAutoGUI pour l'injection d'inputs"
echo "======================================================="
echo ""

source venv/bin/activate

echo "📦 Installation de PyAutoGUI..."
pip install pyautogui

echo ""
echo "✅ Installation terminée!"
echo ""
echo "⚠️  IMPORTANT (macOS uniquement):"
echo "Pour que PyAutoGUI fonctionne, vous devez autoriser l'accessibilité:"
echo ""
echo "  1. Ouvrez: Réglages Système → Confidentialité et sécurité → Accessibilité"
echo "  2. Cliquez sur le bouton '+'"
echo "  3. Ajoutez 'Terminal' à la liste"
echo "  4. Cochez la case pour activer"
echo ""
echo "Vous pouvez maintenant utiliser:"
echo "  python3 script_player.py"
echo ""
