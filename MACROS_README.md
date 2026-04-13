# 🎮 SYSTÈME DE MACROS - PS5 CONTROLLER

## ✅ INSTALLÉ ET PRÊT !

Vous avez maintenant un système complet pour créer des macros textuelles et les faire rejouer automatiquement !

## 🚀 DÉMARRAGE RAPIDE

### 1️⃣ Créez votre macro

Éditez le fichier `macros/mon_script.txt` :

```bash
cd ~/ps5-controller-sdk
nano macros/mon_script.txt
```

Écrivez vos commandes (syntaxe ultra-simple) :

```text
# Mon premier script
tap cross
wait 1.0
tap circle
wait 1.0
tap square
```

### 2️⃣ (Optionnel) Installez PyAutoGUI pour l'injection réelle

**Sur macOS, pour vraiment envoyer les inputs au système** :

```bash
./install_pyautogui.sh
```

Puis autorisez l'accessibilité :
- Réglages Système → Confidentialité → Accessibilité → Ajoutez Terminal

### 3️⃣ Lancez votre macro

```bash
source venv/bin/activate
python3 script_player.py
```

C'est tout ! 🎉

## 📝 SYNTAXE DU FORMAT TEXTE

### Commandes de Base

```text
tap cross              # Appuie sur X
wait 0.5              # Attend 0.5 secondes
hold l1 2.0           # Maintient L1 pendant 2s
stick left 1.0 0.0    # Joystick gauche à droite
trigger r2 1.0        # R2 à fond
```

### Boucles

```text
loop 3                # Répète 3 fois
  tap cross
  wait 1.0
end

loop 0                # Boucle infinie (Ctrl+C pour arrêter)
  tap circle
  wait 2.0
end
```

### Boutons Disponibles

```text
cross, circle, square, triangle
l1, r1, l2, r2, l3, r3
dpad_up, dpad_down, dpad_left, dpad_right
share, options, ps, touchpad
```

## 📂 EXEMPLES FOURNIS

Dans le dossier `macros/`, vous avez déjà :

- `exemple_format.txt` - Documentation complète de la syntaxe
- `hadouken.txt` - Combo de combat style Street Fighter
- `auto_farm.txt` - Farm automatique (boucle infinie)
- `course.txt` - Séquence pour jeu de course
- `mon_script.txt` - Votre fichier perso (à éditer)

## 🎯 BACKENDS DISPONIBLES

Quand vous lancez `script_player.py`, vous choisissez le backend :

### 1. **Visuel** (par défaut) ⭐ RECOMMANDÉ POUR TESTER

Affiche juste les actions. Parfait pour tester vos scripts.

**Avantages** : Fonctionne partout, aucune config

### 2. **PyAutoGUI** ⭐ RECOMMANDÉ POUR macOS

Mappe les boutons sur le clavier (X → Espace, O → E, etc.)

**Nécessite** : `./install_pyautogui.sh` + autorisation accessibilité

**Fonctionne si** : Votre jeu supporte le clavier

### 3. **vJoy** (Windows uniquement)

Crée une vraie manette virtuelle.

**Nécessite** : Windows + driver vJoy

### 4. **Auto**

Choisit automatiquement le meilleur.

## 💡 WORKFLOW RECOMMANDÉ

### Pour Tester un Script

```bash
python3 script_player.py
# → Choisir votre script
# → Backend: Visuel (2)
# → Mode: Test (3)
```

Aucune action réelle, juste pour vérifier la syntaxe.

### Pour Exécuter Réellement

```bash
python3 script_player.py
# → Choisir votre script  
# → Backend: PyAutoGUI (3) ou Auto (1)
# → Mode: Normal (1)
```

Les inputs sont envoyés au système !

## 🎮 UTILISATION AVEC PS REMOTE PLAY

### Configuration

1. Lancez PS Remote Play
2. Dans un autre terminal, lancez votre script
3. Le script enverra des inputs au jeu

### Exemple : Farm Automatique

Fichier `macros/auto_farm.txt` :

```text
loop 0
  tap cross
  wait 5.0
end
```

Lancez-le et laissez tourner !

## 📖 DOCUMENTATION COMPLÈTE

- **INSTALLATION.md** — installation (dépendances, environnement)
- **USAGE.md** — utilisation des macros, GUI, SDK, API
- **GUIDE_INJECTION.md** — guide injection (détails)
- **macros/exemple_format.txt** — référence de syntaxe
- **README.md** — vue d’ensemble du projet

## 🔧 DÉPANNAGE

### "Aucun script trouvé"

Créez un fichier `.txt` dans `macros/` :

```bash
echo "tap cross" > macros/test.txt
```

### "Module pyautogui not found"

Installez PyAutoGUI :

```bash
./install_pyautogui.sh
```

### Les inputs ne sont pas envoyés

1. Vérifiez que vous utilisez PyAutoGUI (pas Visuel)
2. Vérifiez les autorisations d'accessibilité (macOS)
3. Vérifiez que le jeu a le focus

## 🎯 CAS D'USAGE

### ✅ Parfait Pour

- Farming automatique
- Combos répétitifs
- Tests de jeux
- Speedrun practice
- Tutoriels

### ⚠️ Limitations

- Sur macOS, pas de vraie manette virtuelle (mapping clavier)
- Joysticks limités avec PyAutoGUI
- Nécessite que le jeu supporte le clavier (avec PyAutoGUI)

## 🚀 COMMANDES UTILES

```bash
# Liste les macros
ls -lh macros/*.txt

# Édite une macro
nano macros/mon_script.txt

# Lance le player
python3 script_player.py

# Installe PyAutoGUI
./install_pyautogui.sh

# Voir la documentation
cat GUIDE_INJECTION.md
```

## 💻 CRÉEZ VOTRE PREMIÈRE MACRO MAINTENANT

```bash
# 1. Éditez le fichier
nano macros/mon_script.txt

# 2. Écrivez quelque chose de simple
tap cross
wait 1.0
tap circle

# 3. Testez
python3 script_player.py
```

---

**Tout est prêt !** Créez vos macros et amusez-vous bien ! 🎮

Pour des exemples avancés, consultez `GUIDE_INJECTION.md`
