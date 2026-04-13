# 🎮 Guide d'Injection d'Inputs - PS5 Controller

## 📝 Vue d'ensemble

Ce guide explique comment créer des macros en texte simple et les faire rejouer automatiquement sur votre système.

## 🚀 Utilisation Rapide

### 1. Créez votre fichier de macro

Créez un fichier `.txt` dans le dossier `macros/` :

```bash
nano macros/ma_macro.txt
```

### 2. Écrivez votre séquence

```text
# Mon combo
tap cross
wait 0.5
tap circle
wait 0.5
tap square
```

### 3. Exécutez le script

```bash
cd ~/ps5-controller-sdk
source venv/bin/activate
python3 script_player.py
```

Choisissez votre macro et le backend d'injection !

## 📖 Syntaxe du Format de Macro

### Boutons

```text
# Appuie sur un bouton
press cross

# Relâche un bouton
release cross

# Appuie et relâche rapidement (100ms par défaut)
tap cross

# Appuie et relâche avec durée personnalisée
tap cross 0.2

# Maintient un bouton pendant X secondes
hold l1 2.0
```

### Joysticks

```text
# Positionne le joystick gauche (valeurs: -1.0 à 1.0)
stick left 1.0 0.0    # Tout à droite
stick left -1.0 0.0   # Tout à gauche
stick left 0.0 1.0    # Tout en bas
stick left 0.0 -1.0   # Tout en haut

# Joystick droit
stick right 0.5 0.5   # Demi-droite, demi-bas

# Recentre les deux joysticks
stick center
```

### Gâchettes (Triggers)

```text
# Pression L2/R2 (valeurs: 0.0 à 1.0)
trigger l2 1.0    # L2 à fond
trigger r2 0.5    # R2 à moitié
trigger l2 0.0    # L2 relâchée
```

### Timing

```text
# Attend X secondes
wait 0.5
wait 2.0
```

### Boucles

```text
# Répète 3 fois
loop 3
  tap cross
  wait 1.0
end

# Boucle infinie (Ctrl+C pour arrêter)
loop 0
  tap circle
  wait 2.0
end
```

### Commentaires

```text
# Ceci est un commentaire (ignoré)
tap cross  # Commentaire en fin de ligne
```

## 🎯 Boutons Disponibles

```text
cross, circle, square, triangle        # Boutons d'action
l1, r1, l2, r2                         # Gâchettes
l3, r3                                 # Clics joystick
dpad_up, dpad_down, dpad_left, dpad_right  # D-Pad
share, options, ps, touchpad           # Système
```

Alias supportés : `x` pour `cross`, `o` pour `circle`, `up` pour `dpad_up`, etc.

## 🔧 Backends d'Injection

### 1. **Visuel** (par défaut sur macOS)

Affiche seulement les actions dans le terminal, sans injection réelle.

**Utilisation** : Test et débogage

**Installation** : Aucune (inclus)

**Avantages** :
- Fonctionne partout
- Parfait pour tester vos scripts
- Aucun risque

**Inconvénients** :
- N'envoie pas d'inputs au système

### 2. **PyAutoGUI** (recommandé sur macOS)

Mappe les boutons de la manette sur des touches du clavier.

**Utilisation** : Si votre jeu supporte le clavier

**Installation** :
```bash
pip install pyautogui
```

**Sur macOS**, autorisez l'accessibilité :
- Réglages Système → Confidentialité et sécurité → Accessibilité
- Ajoutez Terminal à la liste

**Mapping par défaut** :
```
CROSS     → Espace
CIRCLE    → E
SQUARE    → Q
TRIANGLE  → F
L1        → Shift
R1        → Ctrl
L2        → C
R2        → V
DPAD_UP   → ↑
DPAD_DOWN → ↓
etc.
```

**Avantages** :
- Fonctionne sur macOS
- Pas besoin de drivers
- Facile à configurer

**Inconvénients** :
- Nécessite que le jeu supporte le clavier
- Joysticks limités

### 3. **vJoy** (Windows uniquement)

Crée une vraie manette virtuelle reconnue par tous les jeux.

**Utilisation** : Windows seulement, pour une vraie manette virtuelle

**Installation** :
1. Téléchargez vJoy : https://sourceforge.net/projects/vjoystick/
2. Installez le driver vJoy
3. Installez pyvjoy :
```bash
pip install pyvjoy
```

**Avantages** :
- Vraie manette virtuelle
- Support complet (boutons, joysticks, triggers)
- Fonctionne avec tous les jeux

**Inconvénients** :
- **Windows uniquement**
- Nécessite installation d'un driver

### 4. **Auto**

Choisit automatiquement le meilleur backend disponible :
1. Essaie vJoy (Windows)
2. Essaie PyAutoGUI
3. Utilise Visuel en dernier recours

## 💻 Exemples Complets

### Exemple 1 : Combo de Combat

```text
# Combo Hadouken - Street Fighter
# Fichier: macros/hadouken.txt

# Mouvement circulaire
press dpad_down
wait 0.1
release dpad_down

press dpad_right
wait 0.1
release dpad_right

# Frappe
tap square
wait 0.5
```

### Exemple 2 : Farm Automatique

```text
# Auto-farm : Appuie sur X toutes les 5 secondes
# Fichier: macros/auto_farm.txt

loop 0
  tap cross
  wait 5.0
end
```

### Exemple 3 : Séquence de Course

```text
# Course automobile
# Fichier: macros/course.txt

# Démarrage
trigger r2 1.0
wait 2.0

# Virage à droite
stick left 0.7 0.0
wait 1.0
stick left 0.0 0.0

# Virage à gauche  
stick left -0.7 0.0
wait 1.0
stick left 0.0 0.0

# Freinage
trigger r2 0.0
trigger l2 1.0
wait 0.5
trigger l2 0.0
```

### Exemple 4 : Combo Complexe

```text
# Combo ultime
# Fichier: macros/ultimate.txt

# Charge
hold l1 1.0
tap square
tap square
tap triangle
release l1

wait 0.5

# Mouvement spécial
press dpad_down
press dpad_right
release dpad_down
tap circle
release dpad_right

wait 1.0

# Finisher
tap l2
tap r2
tap triangle
```

## 🎮 Utilisation avec PS Remote Play

### Configuration Recommandée

1. **Backend PyAutoGUI** : Si PS Remote Play supporte le clavier
2. **Lancez PS Remote Play en premier**
3. **Lancez le script player dans un autre terminal**
4. **Testez avec un script simple**

### Workflow

```bash
# Terminal 1 : PS Remote Play
# Lancez l'application PS Remote Play

# Terminal 2 : Script Player
cd ~/ps5-controller-sdk
source venv/bin/activate
python3 script_player.py
# Choisissez backend PyAutoGUI
# Choisissez votre macro
```

## 🔧 Dépannage

### Les inputs ne sont pas détectés

1. **Vérifiez les permissions** (macOS) :
   - Réglages Système → Confidentialité → Accessibilité
   - Autorisez Terminal

2. **Testez avec le backend Visuel** :
   - Vérifiez que votre script est correctement parsé
   - Corrigez les erreurs de syntaxe

3. **Vérifiez que le jeu accepte les inputs** :
   - Testez manuellement avec le clavier
   - Vérifiez le focus de la fenêtre

### Erreurs de syntaxe

```bash
# Ligne invalide détectée
⚠️  Erreur ligne 5: Commande inconnue: pressss
    Ligne: pressss cross
```

Solution : Corrigez la faute de frappe dans votre fichier .txt

### Le timing n'est pas bon

Ajustez les `wait` dans votre script :

```text
# Trop rapide
tap cross
wait 0.1    # ← Augmentez ça
tap circle

# Mieux
tap cross
wait 0.5    # ← Timing plus réaliste
tap circle
```

## 📊 Comparaison des Backends

| Backend    | macOS | Windows | Linux | Vraie Manette | Facilité |
|------------|-------|---------|-------|---------------|----------|
| Visuel     | ✅    | ✅      | ✅    | ❌            | ⭐⭐⭐⭐⭐ |
| PyAutoGUI  | ✅    | ✅      | ✅    | ❌ (clavier)  | ⭐⭐⭐⭐   |
| vJoy       | ❌    | ✅      | ❌    | ✅            | ⭐⭐⭐    |

## 🚀 Astuces Avancées

### 1. Créer des Macros Conditionnelles

Utilisez plusieurs fichiers et lancez-les en séquence.

### 2. Temporisation Précise

```text
# Frames exactes (60 FPS = 0.0167s par frame)
tap cross
wait 0.0167    # 1 frame
tap circle
```

### 3. Combiner Plusieurs Actions

```text
# Actions simultanées (maintenir plusieurs boutons)
press l1
press r1
wait 0.5
tap triangle
release l1
release r1
```

### 4. Séquences Réutilisables

Créez des "sous-macros" et combinez-les :

```bash
# macros/dash.txt
stick left 1.0 0.0
wait 0.2
tap circle
wait 0.2
stick left 0.0 0.0

# macros/combo_with_dash.txt
# (incluez manuellement dash.txt dans votre macro principale)
```

## 📝 Limitations sur macOS

### Injection de Manette Virtuelle

Sur macOS, créer une **vraie manette virtuelle** est très complexe car :
- Nécessite un driver kernel (kext)
- Nécessite de désactiver SIP (System Integrity Protection)
- Apple ne fournit pas d'API publique

### Solutions de Contournement

1. **PyAutoGUI** : Mapper sur clavier (fonctionne bien pour beaucoup de jeux)
2. **Remote Play** : Utiliser en parallèle avec votre vraie manette
3. **Dual-boot Windows** : Utiliser vJoy sur Windows pour une vraie manette virtuelle

## 🎯 Cas d'Usage Recommandés

### ✅ Fonctionne Bien

- Farming automatique (actions répétitives)
- Combos pré-définis
- Tests de jeux
- Création de tutoriels
- Speedrun practice

### ⚠️ Limité

- Jeux nécessitant des inputs analogiques précis (joysticks)
- Jeux ne supportant pas le clavier
- Actions nécessitant des réactions en temps réel

## 📚 Ressources

- **Format de macro** : `macros/exemple_format.txt`
- **Exemples** : Tous les fichiers `macros/*.txt`
- **Documentation SDK** : `README.md`
- **Code source** : `script_player.py`, `virtual_controller.py`

---

**Besoin d'aide ?** Testez d'abord avec le backend Visuel pour vérifier votre script !
