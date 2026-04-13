# 📁 Fichiers du Projet PS5 Macro Player

## 🎮 Applications Principales

### Windows
- **gui_player.py** - Interface graphique Windows (recommandé)
- **build_exe.py** - Script Python pour créer l'exe
- **BUILD.bat** - Script batch pour build automatique (double-clic)
- **script_player.py** - Version console (sans GUI)

### macOS  
- **macro_player.py** - Enregistrement/replay depuis vraie manette
- **example_basic.py** - Exemple de lecture de manette
- **ps5_controller.py** - SDK principal de lecture

## 📚 Documentation

### Guides Principaux
- **INSTALLATION.md** - Installation (Windows, macOS, dépendances, manette)
- **USAGE.md** - Utilisation (macros, GUI, SDK Python, API, dépannage)
- **QUICKSTART.md** - ⭐ Résumé express (renvoie vers INSTALLATION + USAGE)
- **README.md** - Vue d’ensemble du projet
- **README_WINDOWS.md** - Point d’entrée Windows
- **BUILD_WINDOWS.md** - Guide de création d'exe
- **WINDOWS_SETUP.txt** - Installation Windows (texte formaté)
- **GUI_PREVIEW.txt** - Aperçu visuel de l'interface

### Techniques
- **WELCOME.txt** - Introduction originale au projet
- **requirements.txt** - Dépendances Python (macOS)
- **requirements_windows.txt** - Dépendances Windows
- **.gitignore** - Fichiers à ignorer par Git

## 🔧 Core / Backend

- **virtual_controller.py** - Backends d'injection (vJoy, PyAutoGUI, Visual)
- **script_player.py** - Parser et exécuteur de scripts .txt
- **ps5_controller.py** - SDK de lecture de manette

## 📝 Scripts Exemples (macros/)

### Tests & Tutoriels
- **exemple_format.txt** - Guide complet des commandes
- **test_simple.json** - Format JSON (ancien, pour macro_player.py)
- **test_complet.txt** - Test de toutes les commandes
- **mon_script.txt** - Votre script perso

### Jeux de Combat
- **hadouken.txt** - Combo Street Fighter classique
- **combo_fighting.txt** - Enchaînements avancés

### Jeux de Course
- **course.txt** - Accélération et virage

### RPG / Farming
- **auto_farm.txt** - Farming de base
- **fishing_bot.txt** - Pêche automatique en boucle

### Jeux de Plateforme
- **jump_run.txt** - Sauts automatisés

### Utilitaires
- **menu_nav.txt** - Navigation dans menus
- **afk_prevention.txt** - Anti-expulsion AFK

## 🛠️ Fichiers de Build (générés)

Ces fichiers sont créés lors du build (ignorés par Git):

```
dist/
  └── PS5MacroPlayer.exe    # Application Windows finale

build/                       # Fichiers temporaires PyInstaller
__pycache__/                 # Cache Python
*.spec                       # Spec file PyInstaller
```

## 📋 Structure Recommandée

### Pour distribuer sur Windows:
```
PS5MacroPlayer/
├── PS5MacroPlayer.exe
└── macros/
    ├── hadouken.txt
    ├── course.txt
    ├── auto_farm.txt
    └── (vos scripts personnalisés)
```

### Pour développement:
```
ps5-controller-sdk/
├── gui_player.py            # Interface graphique
├── script_player.py         # Version console
├── virtual_controller.py    # Backends
├── build_exe.py            # Build script
├── BUILD.bat               # Build automatique
├── INSTALLATION.md         # Installation
├── USAGE.md                # Utilisation
├── QUICKSTART.md           # ⭐ Résumé express
├── README_WINDOWS.md       # Windows (entrée)
└── macros/                 # Vos scripts
    ├── *.txt
    └── ...
```

## 🎯 Fichiers par Cas d'Usage

### "Je veux créer un exe Windows"
1. BUILD.bat (double-clic)
2. OU: build_exe.py (python build_exe.py)
3. Lire: BUILD_WINDOWS.md

### "Je veux créer mes propres scripts"
1. Voir: exemple_format.txt (dans macros/)
2. Créer: mon_nouveau_script.txt (dans macros/)
3. Tester: Lancer gui_player.py ou script_player.py

### "Je débute avec le projet"
1. QUICKSTART.md
2. INSTALLATION.md puis USAGE.md
3. WINDOWS_SETUP.txt (si Windows)
4. README.md (vue d’ensemble)

### "Je veux lire ma manette PS5 (macOS)"
1. example_basic.py - Test rapide
2. ps5_controller.py - SDK complet
3. macro_player.py - Enregistrement/replay

## 📌 Fichiers Essentiels (ne pas supprimer)

- ✅ gui_player.py
- ✅ script_player.py  
- ✅ virtual_controller.py
- ✅ ps5_controller.py
- ✅ INSTALLATION.md
- ✅ USAGE.md
- ✅ QUICKSTART.md
- ✅ README_WINDOWS.md
- ✅ macros/ (dossier)

## 🗑️ Fichiers Optionnels

- WELCOME.txt (info historique)
- GUI_PREVIEW.txt (juste un aperçu)
- example_*.py (exemples de code)
- test_*.py (tests techniques)

---

Total: ~30 fichiers
Taille: ~500 Ko (sans exe)
Taille exe: ~15-20 MB (avec dépendances)
