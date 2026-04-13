# Installation — PS5 Controller SDK

Guide unique pour installer l’environnement (Windows, macOS) et les dépendances. Pour l’usage quotidien, les scripts et l’API, voir [USAGE.md](USAGE.md).

---

## Prérequis communs

- **Cloner ou télécharger** le dépôt, puis se placer dans le dossier du projet :

```bash
cd ~/ps5-controller-sdk
```

---

<a id="install-windows"></a>

## Windows (Macro Player + PS Remote Play)

### 1. vJoy (manette virtuelle)

1. Téléchargez **vJoy** : [njz3/vJoy — Releases](https://github.com/njz3/vJoy/releases)
2. Installez `vJoySetup.exe`
3. Redémarrez Windows si l’installateur le demande
4. Ouvrez **Configure vJoy** (menu Démarrer) et activez au moins le **périphérique n°1**

### 2. PS Remote Play (optionnel mais courant)

- Téléchargement : [PlayStation Remote Play](https://www.playstation.com/remote-play/)
- Connectez-vous avec votre compte PlayStation

### 3. Dépendances Python (depuis les sources)

```bash
pip install pygame pyvjoy
```

### 4. Build de l’exécutable

- Double-cliquez sur **`BUILD.bat`**, ou suivez [BUILD_WINDOWS.md](BUILD_WINDOWS.md)
- L’exe se trouve sous `dist/PS5MacroPlayer.exe`

### 5. Guide pas à pas détaillé

Pour une procédure ligne à ligne (captures, cas particuliers) : [WINDOWS_SETUP.txt](WINDOWS_SETUP.txt)

---

<a id="install-macos"></a>

## macOS (SDK lecture manette)

### 1. Dépendances Python

```bash
pip3 install -r requirements.txt
```

Ou :

```bash
pip3 install pygame
```

### 2. Connecter la manette PS5

**Bluetooth**

1. Réglages Système → Bluetooth
2. Sur la manette : maintenir **PS + SHARE** environ 3 secondes (barre lumineuse qui clignote)
3. Choisir **DualSense Wireless Controller** dans la liste

**USB**

- Brancher le câble USB-C entre la manette et le Mac

### 3. Limitation macOS

- Lecture des inputs et enregistrement/replay avec la vraie manette : OK
- **Injection** dans PS Remote Play comme sur Windows : non pris en charge de la même façon (voir [USAGE.md](USAGE.md))

### 4. PyAutoGUI (optionnel — injection clavier/souris)

Pour tenter l’injection côté macOS avec `script_player.py` :

```bash
./install_pyautogui.sh
```

Puis : Réglages Système → Confidentialité → **Accessibilité** → ajouter **Terminal** (ou l’IDE qui lance Python).

---

## Vérifier l’installation

| Plateforme | Commande / action |
|------------|-------------------|
| macOS | `python3 example_basic.py` |
| Windows (sources) | `python gui_player.py` après `pip install pygame pyvjoy` |
| Windows (exe) | Lancer `dist/PS5MacroPlayer.exe` |

En cas de problème après installation, voir la section **Dépannage** dans [USAGE.md](USAGE.md).

---

## Liens utiles

- [USAGE.md](USAGE.md) — utilisation, syntaxe des macros, API SDK
- [QUICKSTART.md](QUICKSTART.md) — tout résumer en une page
- [BUILD_WINDOWS.md](BUILD_WINDOWS.md) — création de l’exe
- [README_WINDOWS.md](README_WINDOWS.md) — point d’entrée Windows du projet
