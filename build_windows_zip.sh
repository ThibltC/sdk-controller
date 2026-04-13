#!/bin/bash
# Script pour créer une archive Windows du projet
# Exclut venv/ et les fichiers macOS

echo "📦 Création de l'archive Windows..."
echo ""

# Se place dans le dossier du projet
cd "$(dirname "$0")"

# Supprime l'ancienne archive si elle existe
if [ -f "ps5-controller-sdk-windows.zip" ]; then
    echo "🗑️  Suppression de l'ancienne archive..."
    rm ps5-controller-sdk-windows.zip
fi

# Crée la nouvelle archive
zip -r ps5-controller-sdk-windows.zip \
  gui_player.py \
  script_player.py \
  virtual_controller.py \
  build_exe.py \
  BUILD.bat \
  macro_player.py \
  ps5_controller.py \
  interface.py \
  requirements.txt \
  requirements_windows.txt \
  example_simple.py \
  example_basic.py \
  example_game.py \
  example_remote_play.py \
  example_recorder.py \
  example_monitor.py \
  test_inputs.py \
  test_detection.py \
  README.md \
  README_WINDOWS.md \
  BUILD_WINDOWS.md \
  INSTALLATION.md \
  USAGE.md \
  QUICKSTART.md \
  WINDOWS_SETUP.txt \
  MACROS_README.md \
  GUIDE_INJECTION.md \
  INTERFACE_README.md \
  QUICKSTART_INTERFACE.md \
  GUI_PREVIEW.txt \
  WELCOME.txt \
  INSTALL_RAPIDE.txt \
  macros

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Archive créée avec succès !"
    echo ""
    echo "📁 Fichier : ps5-controller-sdk-windows.zip"
    ls -lh ps5-controller-sdk-windows.zip
    echo ""
    echo "🎯 Tu peux maintenant copier ce fichier sur ta clé USB"
else
    echo ""
    echo "❌ Erreur lors de la création de l'archive"
    exit 1
fi
