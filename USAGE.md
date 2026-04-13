# Utilisation — PS5 Controller SDK

Comment utiliser le **Macro Player** (Windows), les **scripts `.txt`**, et le **SDK Python** (lecture manette, surtout macOS). L’installation est décrite dans [INSTALLATION.md](INSTALLATION.md).

---

<a id="usage-windows"></a>

## Windows — Macro Player (PS Remote Play)

### Exécutable

1. Placez un dossier **`macros`** à côté de `PS5MacroPlayer.exe`
2. Ajoutez vos fichiers `.txt` dans `macros/`
3. Lancez **`PS5MacroPlayer.exe`**

### Depuis les sources

```bash
python gui_player.py
```

### Structure type avec l’exe

```
PS5MacroPlayer/
├── PS5MacroPlayer.exe
└── macros/
    ├── mon_script.txt
    └── ...
```

### Backends (GUI)

1. **Auto** — choisit vJoy → PyAutoGUI → Visuel
2. **vJoy** — manette virtuelle ; **recommandé pour PS Remote Play**
3. **PyAutoGUI** — touches clavier ; utile si le jeu les accepte ; pas adapté à Remote Play comme vJoy
4. **Visuel** — affiche seulement ; pour tester les scripts sans envoyer d’inputs

### Créer un fichier macro (`.txt`)

Exemple minimal :

```txt
# Mon premier script
press cross
wait 1.0
release cross
tap triangle
```

**Commandes courantes**

- `press` / `release` / `tap` / `hold` — boutons
- `stick left/right X Y` — joysticks (-1.0 à 1.0)
- `trigger l2/r2 VALEUR` — gâchettes (0.0 à 1.0)
- `wait SECONDES`
- `loop N` … `end` — boucles (`N = 0` = infini)

**Boutons** : `cross`, `circle`, `square`, `triangle`, `l1`, `r1`, `l2`, `r2`, `l3`, `r3`, `dpad_up`, `dpad_down`, `dpad_left`, `dpad_right`, `share`, `options`, `ps`, `touchpad`

Détails et exemples : dossier **`macros/`**, [MACROS_README.md](MACROS_README.md), [README_WINDOWS.md](README_WINDOWS.md) (résumé).

### Build .exe (rappel)

Voir [BUILD_WINDOWS.md](BUILD_WINDOWS.md) ou `python build_exe.py` après installation de PyInstaller.

---

## macOS — SDK (lecture manette)

### Exemple 1 — Callbacks (recommandé)

```python
from ps5_controller import PS5Controller, PS5Button

controller = PS5Controller(deadzone=0.15)

@controller.on_button_press(PS5Button.CROSS)
def on_cross(state):
    print("Bouton X pressé!")
    print(f"Joystick: {state.joysticks.left_x}, {state.joysticks.left_y}")

@controller.on_button_press(PS5Button.CIRCLE)
def on_circle(state):
    print("Bouton O pressé!")

@controller.on_state_update
def on_update(state):
    if state.triggers.r2 > 0.5:
        print(f"R2: {state.triggers.r2:.2f}")

controller.run(fps=60)
```

### Exemple 2 — Mode simple (polling)

```python
from ps5_controller import PS5ControllerSimple, PS5Button
import time

controller = PS5ControllerSimple(deadzone=0.15)

while True:
    state = controller.update()
    if state.buttons[PS5Button.CROSS]:
        print("X pressé!")
    if abs(state.joysticks.left_x) > 0:
        print(f"Joystick X: {state.joysticks.left_x}")
    if state.triggers.r2 > 0.1:
        print(f"R2: {state.triggers.r2}")
    time.sleep(0.016)

controller.close()
```

### Scripts fournis

| Commande | Rôle |
|----------|------|
| `python3 example_basic.py` | Tous les boutons en temps réel |
| `python3 example_simple.py` | Intégration dans votre boucle |
| `python3 example_game.py` | Mini-démo joystick |
| `python3 macro_player.py` | Enregistrement / replay avec la vraie manette |

---

## API — Boutons (`PS5Button`)

```python
PS5Button.CROSS       # X
PS5Button.CIRCLE      # O
PS5Button.SQUARE      # □
PS5Button.TRIANGLE    # △
PS5Button.L1, PS5Button.R1
PS5Button.L3, PS5Button.R3
PS5Button.SHARE, PS5Button.OPTIONS, PS5Button.PS, PS5Button.TOUCHPAD
PS5Button.DPAD_UP, DPAD_DOWN, DPAD_LEFT, DPAD_RIGHT
```

## API — État (`get_state` / callbacks)

```python
state = controller.get_state()

state.buttons[PS5Button.CROSS]
state.joysticks.left_x, left_y, right_x, right_y
state.triggers.l2, state.triggers.r2
state.connected
```

## API — Callbacks

```python
@controller.on_button_press(PS5Button.CROSS)
def cb(state): ...

@controller.on_button_release(PS5Button.CROSS)
def cb(state): ...

@controller.on_axis_change
def cb(axis_id, value): ...

@controller.on_state_update
def cb(state): ...
```

---

## PS Remote Play

1. Lancez PS Remote Play sur la machine concernée
2. Manette en USB ou Bluetooth
3. La manette peut être partagée entre Remote Play et votre script SDK (macOS lecture)

**Note** : pour n’utiliser que le SDK, fermez Remote Play.

---

## Configuration SDK

**Zone morte**

```python
PS5Controller(deadzone=0.15)   # recommandé
PS5Controller(deadzone=0.20)   # plus strict
PS5Controller(deadzone=0.0)    # aucune
```

**FPS**

```python
controller.run(fps=60)   # défaut
controller.run(fps=120)
controller.run(fps=30)
```

---

<a id="depannage"></a>

## Dépannage

### Manette non détectée (macOS / SDK)

1. Vérifier USB ou Bluetooth
2. Reconnecter la manette
3. Fermer les autres apps qui la capturent
4. Relancer le script

### Joysticks qui dérivent

```python
controller = PS5Controller(deadzone=0.20)
```

### Latence

1. Préférer USB au Bluetooth
2. Augmenter le FPS : `controller.run(fps=120)`
3. Réduire la charge CPU en arrière-plan

### Windows — « vJoy device not found »

1. vJoy installé et PC redémarré si besoin
2. **Configure vJoy** → device **#1** activé
3. Relancer l’application

### Windows — Remote Play ne reçoit pas les inputs

1. Backend **vJoy** (pas PyAutoGUI pour ce cas)
2. vJoy correctement configuré
3. Paramètres manette dans Remote Play
4. Redémarrer Remote Play

### Script macro qui ne tourne pas

1. Syntaxe du `.txt`
2. Messages dans le journal (GUI)
3. Tester avec le backend **Visuel**

### Vérifier pygame

```bash
pip3 list | grep pygame
```

---

## Cas d’usage récapitulatifs

| Besoin | Solution |
|--------|----------|
| Windows + Remote Play + macros | `PS5MacroPlayer.exe` ou `gui_player.py` + **vJoy** |
| Windows + jeu PC au clavier | `script_player.py` + **PyAutoGUI** possible |
| macOS + injection type Remote Play | non supporté comme sur Windows |
| macOS + enregistrer / rejouer à la manette | `macro_player.py` |

---

## Avertissement (macros)

- Usage raisonnable et conforme aux règles des jeux / services
- Risque de sanctions sur les jeux en ligne si triche ou automation interdite

---

## Structure utile du dépôt

```
ps5-controller-sdk/
├── ps5_controller.py    # SDK
├── gui_player.py        # GUI Windows
├── example_*.py
├── macros/              # Scripts .txt
├── INSTALLATION.md
└── USAGE.md
```

Pour l’historique des fonctionnalités et la feuille de route, voir [README.md](README.md).
