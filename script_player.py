#!/usr/bin/env python3
"""
Macro Script Player - Exécute des scripts de macros au format texte
Lit un fichier .txt et exécute les commandes pour simuler les inputs de la manette
"""

import time
import re
from dataclasses import dataclass
from typing import List, Optional, Dict, Any
from enum import Enum
import os
from virtual_controller import VirtualController


class CommandType(Enum):
    """Types de commandes"""
    PRESS = "press"
    RELEASE = "release"
    TAP = "tap"
    HOLD = "hold"
    STICK = "stick"
    TRIGGER = "trigger"
    WAIT = "wait"
    LOOP = "loop"
    END = "end"
    COMMENT = "#"


@dataclass
class Command:
    """Représente une commande de macro"""
    type: CommandType
    args: List[Any]
    line_number: int
    
    def __repr__(self):
        return f"Command({self.type.value}, {self.args})"


class MacroScript:
    """Parse et exécute un script de macro"""
    
    # Mapping des noms de boutons
    BUTTON_NAMES = {
        'cross': 'CROSS', 'x': 'CROSS',
        'circle': 'CIRCLE', 'o': 'CIRCLE',
        'square': 'SQUARE',
        'triangle': 'TRIANGLE',
        'l1': 'L1', 'r1': 'R1',
        'l2': 'L2', 'r2': 'R2',
        'l3': 'L3', 'r3': 'R3',
        'dpad_up': 'DPAD_UP', 'up': 'DPAD_UP',
        'dpad_down': 'DPAD_DOWN', 'down': 'DPAD_DOWN',
        'dpad_left': 'DPAD_LEFT', 'left': 'DPAD_LEFT',
        'dpad_right': 'DPAD_RIGHT', 'right': 'DPAD_RIGHT',
        'share': 'SHARE',
        'options': 'OPTIONS',
        'ps': 'PS',
        'touchpad': 'TOUCHPAD'
    }
    
    def __init__(self, filepath: str, backend: str = 'auto'):
        self.filepath = filepath
        self.commands: List[Command] = []
        self.backend_type = backend
        self.controller: Optional[VirtualController] = None
        self.current_state = {
            'buttons': {},
            'left_stick': {'x': 0.0, 'y': 0.0},
            'right_stick': {'x': 0.0, 'y': 0.0},
            'l2': 0.0,
            'r2': 0.0
        }
        
    def parse(self):
        """Parse le fichier de script"""
        print(f"📖 Lecture du script: {self.filepath}")
        
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"Fichier introuvable: {self.filepath}")
        
        with open(self.filepath, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        for line_num, line in enumerate(lines, 1):
            # Nettoie la ligne
            line = line.strip()
            
            # Ignore les lignes vides
            if not line:
                continue
            
            # Ignore les commentaires
            if line.startswith('#'):
                continue
            
            try:
                cmd = self._parse_line(line, line_num)
                if cmd:
                    self.commands.append(cmd)
            except Exception as e:
                print(f"⚠️  Erreur ligne {line_num}: {e}")
                print(f"    Ligne: {line}")
        
        print(f"✅ {len(self.commands)} commandes chargées\n")
        return self.commands
    
    def _parse_line(self, line: str, line_num: int) -> Optional[Command]:
        """Parse une ligne de commande"""
        parts = line.split()
        if not parts:
            return None
        
        cmd = parts[0].lower()
        args = parts[1:]
        
        # PRESS
        if cmd == 'press':
            if len(args) < 1:
                raise ValueError("press nécessite un bouton")
            button = self._normalize_button(args[0])
            return Command(CommandType.PRESS, [button], line_num)
        
        # RELEASE
        elif cmd == 'release':
            if len(args) < 1:
                raise ValueError("release nécessite un bouton")
            button = self._normalize_button(args[0])
            return Command(CommandType.RELEASE, [button], line_num)
        
        # TAP
        elif cmd == 'tap':
            if len(args) < 1:
                raise ValueError("tap nécessite un bouton")
            button = self._normalize_button(args[0])
            duration = float(args[1]) if len(args) > 1 else 0.1
            return Command(CommandType.TAP, [button, duration], line_num)
        
        # HOLD
        elif cmd == 'hold':
            if len(args) < 2:
                raise ValueError("hold nécessite un bouton et une durée")
            button = self._normalize_button(args[0])
            duration = float(args[1])
            return Command(CommandType.HOLD, [button, duration], line_num)
        
        # STICK
        elif cmd == 'stick':
            if len(args) < 1:
                raise ValueError("stick nécessite left/right ou center")
            
            stick = args[0].lower()
            if stick == 'center':
                return Command(CommandType.STICK, ['center'], line_num)
            elif stick in ['left', 'right']:
                if len(args) < 3:
                    raise ValueError(f"stick {stick} nécessite x et y")
                x = float(args[1])
                y = float(args[2])
                return Command(CommandType.STICK, [stick, x, y], line_num)
            else:
                raise ValueError(f"stick invalide: {stick}")
        
        # TRIGGER
        elif cmd == 'trigger':
            if len(args) < 2:
                raise ValueError("trigger nécessite l2/r2 et une valeur")
            trigger = args[0].lower()
            if trigger not in ['l2', 'r2']:
                raise ValueError(f"trigger invalide: {trigger}")
            value = float(args[1])
            return Command(CommandType.TRIGGER, [trigger, value], line_num)
        
        # WAIT
        elif cmd == 'wait':
            if len(args) < 1:
                raise ValueError("wait nécessite une durée")
            duration = float(args[0])
            return Command(CommandType.WAIT, [duration], line_num)
        
        # LOOP
        elif cmd == 'loop':
            if len(args) < 1:
                raise ValueError("loop nécessite un nombre d'itérations")
            count = int(args[0])
            return Command(CommandType.LOOP, [count], line_num)
        
        # END
        elif cmd == 'end':
            return Command(CommandType.END, [], line_num)
        
        else:
            raise ValueError(f"Commande inconnue: {cmd}")
    
    def _normalize_button(self, button: str) -> str:
        """Normalise le nom d'un bouton"""
        button_lower = button.lower()
        if button_lower in self.BUTTON_NAMES:
            return self.BUTTON_NAMES[button_lower]
        raise ValueError(f"Bouton inconnu: {button}")
    
    def execute(self, dry_run=False, verbose=True):
        """
        Exécute le script
        
        Args:
            dry_run: Si True, affiche seulement les commandes sans les exécuter
            verbose: Si True, affiche les actions en cours
        """
        if not self.commands:
            print("❌ Aucune commande à exécuter")
            return
        
        print(f"▶️  EXÉCUTION DU SCRIPT")
        if dry_run:
            print("   (Mode test - aucune action réelle)\n")
            self.controller = None
        else:
            # Initialise le contrôleur virtuel
            print(f"   Backend: {self.backend_type}\n")
            try:
                self.controller = VirtualController(backend=self.backend_type)
            except Exception as e:
                print(f"⚠️  Impossible d'initialiser le backend: {e}")
                print("   Utilisation du mode visuel (test)\n")
                self.controller = VirtualController(backend='visual')
        print()
        
        try:
            self._execute_commands(self.commands, dry_run, verbose)
        except KeyboardInterrupt:
            print("\n\n⏹️  Arrêt demandé")
        finally:
            if self.controller:
                self.controller.close()
        
        print("\n✅ Exécution terminée!")
    
    def _execute_commands(self, commands: List[Command], dry_run: bool, verbose: bool, indent: int = 0):
        """Exécute une liste de commandes (avec support des boucles)"""
        i = 0
        while i < len(commands):
            cmd = commands[i]
            prefix = "  " * indent
            
            if cmd.type == CommandType.LOOP:
                # Trouve le END correspondant
                loop_count = cmd.args[0]
                loop_start = i + 1
                loop_end = self._find_loop_end(commands, loop_start)
                
                if loop_end == -1:
                    raise ValueError(f"Ligne {cmd.line_number}: loop sans end correspondant")
                
                loop_commands = commands[loop_start:loop_end]
                
                if verbose:
                    loop_text = "infini" if loop_count == 0 else f"{loop_count} fois"
                    print(f"{prefix}🔄 Boucle {loop_text}")
                
                # Exécute la boucle
                iteration = 0
                try:
                    while True:
                        iteration += 1
                        if loop_count > 0 and iteration > loop_count:
                            break
                        
                        if verbose and loop_count != 1:
                            print(f"{prefix}  → Itération {iteration}")
                        
                        self._execute_commands(loop_commands, dry_run, verbose, indent + 1)
                        
                        if loop_count == 0:  # Boucle infinie
                            time.sleep(0.1)  # Petite pause
                
                except KeyboardInterrupt:
                    print(f"\n{prefix}  ⏹️  Boucle interrompue")
                    raise
                
                i = loop_end + 1  # Saute jusqu'après le END
                continue
            
            elif cmd.type == CommandType.END:
                # Devrait être géré par la boucle
                i += 1
                continue
            
            # Exécute la commande
            self._execute_single_command(cmd, dry_run, verbose, prefix)
            i += 1
    
    def _find_loop_end(self, commands: List[Command], start: int) -> int:
        """Trouve le END correspondant à un LOOP"""
        depth = 1
        for i in range(start, len(commands)):
            if commands[i].type == CommandType.LOOP:
                depth += 1
            elif commands[i].type == CommandType.END:
                depth -= 1
                if depth == 0:
                    return i
        return -1
    
    def _execute_single_command(self, cmd: Command, dry_run: bool, verbose: bool, prefix: str = ""):
        """Exécute une commande simple"""
        
        if cmd.type == CommandType.PRESS:
            button = cmd.args[0]
            if verbose:
                print(f"{prefix}⬇️  Press {button}")
            if not dry_run and self.controller:
                self.current_state['buttons'][button] = True
                self.controller.press(button)
        
        elif cmd.type == CommandType.RELEASE:
            button = cmd.args[0]
            if verbose:
                print(f"{prefix}⬆️  Release {button}")
            if not dry_run and self.controller:
                self.current_state['buttons'][button] = False
                self.controller.release(button)
        
        elif cmd.type == CommandType.TAP:
            button = cmd.args[0]
            duration = cmd.args[1] if len(cmd.args) > 1 else 0.1
            if verbose:
                print(f"{prefix}👆 Tap {button} ({duration}s)")
            if not dry_run and self.controller:
                self.controller.tap(button, duration)
        
        elif cmd.type == CommandType.HOLD:
            button = cmd.args[0]
            duration = cmd.args[1]
            if verbose:
                print(f"{prefix}⏱️  Hold {button} pendant {duration}s")
            if not dry_run and self.controller:
                self.controller.press(button)
                time.sleep(duration)
                self.controller.release(button)
        
        elif cmd.type == CommandType.STICK:
            if cmd.args[0] == 'center':
                if verbose:
                    print(f"{prefix}🎯 Centre les joysticks")
                if not dry_run and self.controller:
                    self.current_state['left_stick'] = {'x': 0.0, 'y': 0.0}
                    self.current_state['right_stick'] = {'x': 0.0, 'y': 0.0}
                    self.controller.set_stick('left', 0.0, 0.0)
                    self.controller.set_stick('right', 0.0, 0.0)
            else:
                stick = cmd.args[0]
                x, y = cmd.args[1], cmd.args[2]
                if verbose:
                    print(f"{prefix}🕹️  Joystick {stick}: ({x:+.2f}, {y:+.2f})")
                if not dry_run and self.controller:
                    self.current_state[f'{stick}_stick'] = {'x': x, 'y': y}
                    self.controller.set_stick(stick, x, y)
        
        elif cmd.type == CommandType.TRIGGER:
            trigger = cmd.args[0]
            value = cmd.args[1]
            if verbose:
                print(f"{prefix}🎮 {trigger.upper()}: {value:.2f}")
            if not dry_run and self.controller:
                self.current_state[trigger] = value
                self.controller.set_trigger(trigger, value)
        
        elif cmd.type == CommandType.WAIT:
            duration = cmd.args[0]
            if verbose:
                print(f"{prefix}⏳ Attente {duration}s")
            if not dry_run:
                time.sleep(duration)


def main():
    """Interface en ligne de commande"""
    import sys
    import glob
    
    print("""
╔══════════════════════════════════════════════════════════╗
║        📜 MACRO SCRIPT PLAYER - PS5 CONTROLLER          ║
║                                                          ║
║  Exécute des scripts de macros au format texte          ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    # Liste les scripts disponibles
    macro_files = glob.glob("macros/*.txt")
    
    if not macro_files:
        print("❌ Aucun script trouvé dans le dossier 'macros/'")
        print("\nCréez un fichier .txt dans 'macros/' avec vos commandes.")
        print("Voir 'macros/exemple_format.txt' pour la syntaxe.\n")
        return
    
    print("📂 Scripts disponibles:\n")
    for i, filepath in enumerate(macro_files, 1):
        filename = os.path.basename(filepath)
        # Compte les lignes
        with open(filepath, 'r') as f:
            lines = [l.strip() for l in f.readlines() if l.strip() and not l.strip().startswith('#')]
        print(f"  {i}. {filename:30} ({len(lines)} commandes)")
    
    print()
    
    try:
        choice = input("Quel script voulez-vous exécuter? (numéro ou nom): ").strip()
        
        # Par numéro
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(macro_files):
                filepath = macro_files[idx]
            else:
                print("❌ Numéro invalide!")
                return
        # Par nom
        else:
            if not choice.endswith('.txt'):
                choice += '.txt'
            filepath = os.path.join('macros', choice)
            if not os.path.exists(filepath):
                print(f"❌ Fichier introuvable: {filepath}")
                return
        
        # Choix du backend
        print("\nBackend d'injection:")
        print("  1. Auto (choisit automatiquement)")
        print("  2. Visuel (affiche seulement - pour test)")
        print("  3. PyAutoGUI (mappe sur clavier)")
        print("  4. vJoy (manette virtuelle - Windows uniquement)")
        
        backend_choice = input("\nBackend? (1/2/3/4, défaut=1): ").strip() or "1"
        
        backend_map = {
            '1': 'auto',
            '2': 'visual',
            '3': 'pyautogui',
            '4': 'vjoy'
        }
        backend = backend_map.get(backend_choice, 'auto')
        
        # Parse le script
        script = MacroScript(filepath, backend=backend)
        script.parse()
        
        # Demande les options
        print("\nOptions:")
        print("  1. Exécution normale (affiche les actions)")
        print("  2. Mode silencieux (aucun affichage)")
        print("  3. Test (affiche sans exécuter)")
        
        mode = input("\nMode? (1/2/3, défaut=1): ").strip() or "1"
        
        dry_run = (mode == "3")
        verbose = (mode != "2")
        
        print()
        input("Appuyez sur ENTRÉE pour démarrer (Ctrl+C pour arrêter)...")
        print()
        
        # Exécute
        script.execute(dry_run=dry_run, verbose=verbose)
    
    except KeyboardInterrupt:
        print("\n\n👋 Au revoir!")
    except Exception as e:
        print(f"\n❌ Erreur: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
