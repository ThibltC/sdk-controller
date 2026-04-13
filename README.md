# 🎮 PS5 Controller SDK & Macro Player

SDK Python complet pour utiliser votre manette PS5 + Application Windows pour automatiser des actions.

## 🌟 **NOUVEAU: Interface Graphique Unifiée!**

**Testez, enregistrez et rejouez vos macros avec une interface moderne à 3 onglets!**

```bash
./lancer_interface.sh
```

- **🕹️ Test des Inputs** - Monitore votre manette en temps réel
- **🔴 Enregistrer** - Créez de nouvelles macros
- **▶️ Lire Macros** - Rejouez vos macros

👉 **[QUICKSTART_INTERFACE.md](QUICKSTART_INTERFACE.md)** — démarrer l'interface en 30 secondes

👉 **[INSTALLATION.md](INSTALLATION.md)** — installer vJoy, Python, la manette, le build Windows  
👉 **[USAGE.md](USAGE.md)** — Macro Player, syntaxe des macros, SDK Python, API, dépannage  
👉 [QUICKSTART.md](QUICKSTART.md) — tout résumer sur une page  
👉 [README_WINDOWS.md](README_WINDOWS.md) — point d’entrée Windows  
👉 [WINDOWS_SETUP.txt](WINDOWS_SETUP.txt) — installation Windows pas à pas

---

## 📦 Trois modes d'utilisation

### 🎨 1. Interface Graphique Unifiée (Nouveau!)
- ✅ **Test en temps réel** de tous les inputs de votre manette
- ✅ **Enregistrement de macros** directement avec votre manette
- ✅ **Lecture de macros** (une fois ou en boucle)
- ✅ **Interface moderne** avec 3 onglets et logs style terminal
- ✅ **Compatible macOS et Windows** (lecture/enregistrement)
- 📄 Voir [QUICKSTART_INTERFACE.md](QUICKSTART_INTERFACE.md) et [INTERFACE_README.md](INTERFACE_README.md)

### 🪟 2. Mode Windows - Macro Player (Injection d'inputs)
- ✅ **Interface graphique** pour scripts textuels (.txt)
- ✅ **Scripts automatisés** pour PS Remote Play
- ✅ **Backend vJoy** - manette virtuelle
- ✅ **Fonctionne avec tous les jeux**
- 📄 Voir [README_WINDOWS.md](README_WINDOWS.md)

### 🍎 3. Mode macOS - SDK Lecture (Lecture de manette)
- ✅ Lecture de tous les boutons et inputs
- ✅ Enregistrement/replay de macros depuis vraie manette (CLI)
- ❌ Pas d'injection dans PS Remote Play (limitation macOS)
- 📄 Voir [USAGE.md](USAGE.md)

---

## 🚀 Démarrage rapide

| Étape | Où lire |
|--------|---------|
| Installer (Windows / macOS, dépendances, manette) | [INSTALLATION.md](INSTALLATION.md) |
| Utiliser (GUI, macros `.txt`, code Python, API) | [USAGE.md](USAGE.md) |
| Résumé express | [QUICKSTART.md](QUICKSTART.md) |

---

## 📸 Aperçu de l'interface Windows

Voir [GUI_PREVIEW.txt](GUI_PREVIEW.txt) pour un aperçu de l'interface graphique.

---

## 📚 Documentation

| Document | Description |
|----------|-------------|
| [INSTALLATION.md](INSTALLATION.md) | 📥 Installation (Windows, macOS, vJoy, Python, manette) |
| [USAGE.md](USAGE.md) | 📖 Utilisation (macros, GUI, SDK, API, dépannage) |
| [QUICKSTART.md](QUICKSTART.md) | 🚀 Résumé sur une page |
| [README_WINDOWS.md](README_WINDOWS.md) | 🪟 Point d’entrée Windows |
| [BUILD_WINDOWS.md](BUILD_WINDOWS.md) | 🔨 Création de l’exe |
| [WINDOWS_SETUP.txt](WINDOWS_SETUP.txt) | 📋 Windows pas à pas |
| [MACROS_README.md](MACROS_README.md) | 📝 Détail du système de macros |
| Ce README | Vue d’ensemble du projet |

---

## ✨ Fonctionnalités SDK (macOS)

- ✅ Lecture de tous les boutons (X, O, □, △, L1, R1, L2, R2, etc.)
- ✅ Support des joysticks gauche et droit avec zone morte configurable
- ✅ Lecture des gâchettes L2 et R2 (valeurs analogiques)
- ✅ D-Pad complet (haut, bas, gauche, droite)
- ✅ Détection du touchpad et boutons PS/OPTIONS/SHARE
- ✅ Système de callbacks pour réagir aux événements
- ✅ Enregistrement/replay de macros depuis vraie manette
- ✅ Compatible macOS (et Linux/Windows pour la lecture)

Tout ce qui concerne **l’installation** (dépendances, vJoy, manette, build) est dans **[INSTALLATION.md](INSTALLATION.md)**.  
Tout ce qui concerne **l’utilisation** (exemples Python, macros, API, configuration, dépannage) est dans **[USAGE.md](USAGE.md)**.

## 📝 Structure du projet

```
ps5-controller-sdk/
├── ps5_controller.py      # SDK principal
├── example_basic.py       # Exemple avec callbacks
├── example_simple.py      # Exemple simple
├── example_game.py        # Mini-jeu de démonstration
├── requirements.txt       # Dépendances
├── INSTALLATION.md        # Guide d’installation
├── USAGE.md               # Guide d’utilisation
└── README.md              # Ce fichier
```

## ✅ Nouvelles fonctionnalités (2024)

- ✅ **Interface graphique Windows** (gui_player.py)
- ✅ **Script Player** avec format texte simple
- ✅ **Support vJoy** pour Windows + PS Remote Play
- ✅ **8+ exemples de scripts** prêts à l'emploi
- ✅ **Build automatique** en .exe

## 🔜 Améliorations futures

- [ ] Support du retour haptique (vibrations)
- [ ] Support du touchpad avec coordonnées
- [ ] LED de la manette (changement de couleur)
- [ ] Support de plusieurs manettes simultanées
- [ ] Backend macOS pour injection (foohid)

## 📄 Licence

Ce projet est open source et libre d'utilisation.

## 🤝 Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer des améliorations
- Ajouter des exemples

## 💡 Support

1. **Dépannage** : [USAGE.md — Dépannage](USAGE.md#depannage)  
2. **Installation** : [INSTALLATION.md](INSTALLATION.md)  
3. Vérifier pygame : `pip3 list | grep pygame`  
4. Tester la manette : `python3 example_basic.py`

---

Créé avec ❤️ pour les gamers qui codent 🎮
