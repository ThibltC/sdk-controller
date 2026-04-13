#!/usr/bin/env python3
"""
Script pour créer l'exécutable Windows
Lance ce script pour générer PS5MacroPlayer.exe
"""

import os
import sys
import subprocess

def build_exe():
    """Crée l'exécutable avec PyInstaller"""
    
    print("🔨 Construction de l'exécutable Windows...")
    print("=" * 60)
    
    # Vérifie que PyInstaller est installé
    try:
        import PyInstaller
    except ImportError:
        print("❌ PyInstaller n'est pas installé!")
        print("\nInstallez-le avec:")
        print("  pip install pyinstaller")
        return False
    
    # Paramètres PyInstaller
    cmd = [
        "pyinstaller",
        "--name=PS5MacroPlayer",
        "--onefile",
        "--windowed",
        "--icon=icon.ico" if os.path.exists("icon.ico") else "",
        "--add-data=macros;macros",
        "gui_player.py"
    ]
    
    # Retire l'option icon si le fichier n'existe pas
    cmd = [arg for arg in cmd if arg]
    
    print(f"\n📦 Commande: {' '.join(cmd)}\n")
    
    try:
        result = subprocess.run(cmd, check=True)
        
        print("\n" + "=" * 60)
        print("✅ BUILD RÉUSSI!")
        print("=" * 60)
        print("\n📁 L'exécutable se trouve dans:")
        print("   dist/PS5MacroPlayer.exe")
        print("\n📋 Pour distribuer:")
        print("   1. Copiez dist/PS5MacroPlayer.exe")
        print("   2. Copiez le dossier 'macros/' avec vos scripts")
        print("   3. Sur Windows, installez vJoy:")
        print("      https://github.com/njz3/vJoy/releases")
        print("\n🎮 Utilisez PS5MacroPlayer.exe sur Windows!")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Erreur lors du build: {e}")
        return False
    except KeyboardInterrupt:
        print("\n\n⚠️ Build annulé")
        return False


if __name__ == "__main__":
    success = build_exe()
    sys.exit(0 if success else 1)
