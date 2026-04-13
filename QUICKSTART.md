# 🎮 PS5 Macro Player — Guide rapide

Ce fichier résume l’essentiel. Pour le détail, la doc est **scindée en deux** :

- **[INSTALLATION.md](INSTALLATION.md)** — tout installer (Windows, macOS, vJoy, Python, manette)
- **[USAGE.md](USAGE.md)** — tout utiliser (GUI, macros, SDK, API, dépannage)

---

## 📥 Installation (résumé)

### Windows (recommandé pour PS Remote Play)

1. Télécharger le projet sur le PC
2. Installer **vJoy** : [njz3/vJoy — Releases](https://github.com/njz3/vJoy/releases)
3. Lancer **`BUILD.bat`** (ou suivre [BUILD_WINDOWS.md](BUILD_WINDOWS.md))
4. Exécuter `dist/PS5MacroPlayer.exe`

➜ **Détail** : [INSTALLATION.md — Windows](INSTALLATION.md#install-windows) · [WINDOWS_SETUP.txt](WINDOWS_SETUP.txt)

### macOS (lecture manette)

```bash
pip3 install pygame
```

Connecter la manette (USB ou Bluetooth : **PS + SHARE** pour l’appairage).

➜ **Détail** : [INSTALLATION.md — macOS](INSTALLATION.md#install-macos)

---

## 📖 Utilisation (résumé)

### Windows

- Ouvrir l’interface graphique (`PS5MacroPlayer.exe` ou `python gui_player.py`)
- Placer vos scripts `.txt` dans le dossier **`macros/`**

### macOS

```bash
python3 example_basic.py    # test lecture manette
python3 macro_player.py     # enregistrement / replay
```

### Créer une macro (`.txt` dans `macros/`)

```txt
press cross
wait 1.0
release cross
tap triangle
```

➜ **Syntaxe complète, backends, API Python, exemples** : [USAGE.md](USAGE.md)  
➜ **Macros détaillées** : [MACROS_README.md](MACROS_README.md)

---

## 🎯 Cas d’usage

| Situation | Voir |
|-----------|------|
| Windows + PS Remote Play | [USAGE.md — Macro Player](USAGE.md#usage-windows) |
| Windows + jeu au clavier | [USAGE.md](USAGE.md) (PyAutoGUI) |
| macOS + Remote Play avec injection comme Windows | ❌ non supporté de la même façon |
| macOS + enregistrer / rejouer à la manette | `macro_player.py` dans [USAGE.md](USAGE.md) |

---

## 🆘 Aide

- **Problème d’install** → [INSTALLATION.md](INSTALLATION.md)  
- **Problème d’usage / bugs macro / API** → [USAGE.md — Dépannage](USAGE.md#depannage)  
- **Windows** : [README_WINDOWS.md](README_WINDOWS.md)

Bon gaming automatisé! 🎮✨
