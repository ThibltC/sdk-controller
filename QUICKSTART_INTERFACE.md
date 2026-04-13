# 🎮 Interface Graphique - Démarrage Rapide

## ✅ Installation et Lancement

### Option 1 : Script automatique (recommandé)

```bash
./lancer_interface.sh
```

Le script va automatiquement :
- Vérifier l'environnement virtuel
- Installer les dépendances si nécessaire
- Lancer l'interface

### Option 2 : Manuel

```bash
# Activer l'environnement virtuel
source venv/bin/activate

# Lancer l'interface
python3 interface.py
```

### Option 3 : Direct avec le venv

```bash
venv/bin/python3 interface.py
```

## 🚀 Première utilisation

Si c'est votre première fois :

```bash
# 1. Créer l'environnement virtuel (si nécessaire)
python3 -m venv venv

# 2. Installer pygame
venv/bin/pip install pygame

# 3. Lancer l'interface
./lancer_interface.sh
```

## 🎯 Utilisation

### 1️⃣ Test des Inputs (Onglet 1)

```
▶️ Démarrer le Monitoring
→ Appuyez sur les boutons de votre manette
→ Observez les inputs en temps réel
⏹️ Arrêter quand terminé
```

### 2️⃣ Enregistrer une Macro (Onglet 2)

```
1. Donnez un nom à votre macro
2. 🔴 Commencer l'Enregistrement
3. Appuyez sur TRIANGLE (△) pour démarrer
4. Effectuez vos actions
5. Appuyez sur CIRCLE (O) pour arrêter
6. ✅ La macro est automatiquement sauvegardée
```

### 3️⃣ Rejouer une Macro (Onglet 3)

```
1. Sélectionnez une macro dans la liste
2. Consultez les infos (durée, frames, date)
3. Cliquez sur:
   - ▶️ Jouer (une fois) : Exécution unique
   - 🔄 Jouer en Boucle : Répétition infinie
```

## 📋 Prérequis

- ✅ Python 3.7+
- ✅ pygame (installé automatiquement)
- ✅ Manette PS5 connectée (USB ou Bluetooth)

## 🔧 Dépannage Rapide

### Erreur "No module named 'pygame'"

```bash
# Réinstaller pygame
venv/bin/pip install pygame
```

### Erreur "Aucune manette détectée"

1. Vérifiez que votre manette est connectée (câble USB ou Bluetooth)
2. Sur macOS, fermez PS Remote Play s'il est ouvert
3. Reconnectez la manette
4. Relancez l'interface

### L'interface ne se lance pas

```bash
# Vérifier que tkinter est installé (généralement inclus avec Python)
python3 -c "import tkinter; print('tkinter OK')"

# Si tkinter manque sur macOS
brew install python-tk@3.9
```

## 💡 Astuces

- **Enregistrement** : Les boutons TRIANGLE, CIRCLE et PS ne sont pas enregistrés (ils servent de contrôles)
- **Precision** : Les joysticks ont une zone morte de 0.15 pour éviter le drift
- **Format** : Les macros sont sauvegardées en JSON dans `macros/`
- **Compatible** : Fonctionne avec les macros de `macro_player.py`

## 📁 Structure

```
ps5-controller-sdk/
├── interface.py           # ← L'interface graphique
├── lancer_interface.sh    # ← Script de lancement
├── venv/                  # Environnement virtuel
│   └── ...
└── macros/                # Vos macros enregistrées
    ├── macro_001.json
    └── ...
```

## 🎮 Profitez!

L'interface est maintenant prête. Connectez votre manette PS5 et amusez-vous bien!

Pour plus d'informations, consultez `INTERFACE_README.md`
