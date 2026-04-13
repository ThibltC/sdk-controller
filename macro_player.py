#!/usr/bin/env python3
"""
Macro Player pour PS5 Controller
Enregistrez et rejouez automatiquement des séquences de boutons
"""

from ps5_controller import PS5ControllerSimple, PS5Button
import json
import time
import os
from datetime import datetime
import glob


class MacroPlayer:
    """Gestionnaire de macros pour la manette PS5"""
    
    def __init__(self):
        self.macros = {}
        self.macros_dir = "macros"
        
        # Crée le dossier macros s'il n'existe pas
        if not os.path.exists(self.macros_dir):
            os.makedirs(self.macros_dir)
            print(f"📁 Dossier '{self.macros_dir}' créé")
    
    def record_macro(self, name=None):
        """Enregistre une nouvelle macro"""
        print("\n🎬 ENREGISTREMENT DE MACRO")
        print("="*60)
        
        if name is None:
            name = input("Nom de la macro (ou Entrée pour auto): ").strip()
            if not name:
                name = f"macro_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        print(f"\n📝 Enregistrement: {name}")
        print("\nCommandes:")
        print("  - Appuyez sur TRIANGLE pour DÉMARRER l'enregistrement")
        print("  - Appuyez sur CIRCLE pour ARRÊTER l'enregistrement")
        print("  - Appuyez sur PS pour ANNULER")
        print()
        
        controller = PS5ControllerSimple(deadzone=0.15)
        
        if not controller.joystick:
            print("❌ Pas de manette détectée!")
            return None
        
        # Attend le début
        print("⏳ En attente... Appuyez sur TRIANGLE pour commencer")
        while True:
            state = controller.update()
            if state.buttons[PS5Button.TRIANGLE]:
                break
            if state.buttons[PS5Button.PS]:
                print("❌ Annulé")
                controller.close()
                return None
            time.sleep(0.016)
        
        # Petit délai
        time.sleep(0.3)
        
        # Enregistrement
        print("\n🔴 ENREGISTREMENT EN COURS...")
        print("(Appuyez sur CIRCLE pour arrêter)\n")
        
        recording = []
        start_time = time.time()
        last_triangle = True
        last_circle = False
        
        try:
            while True:
                state = controller.update()
                current_time = time.time() - start_time
                
                # Arrête avec CIRCLE
                if state.buttons[PS5Button.CIRCLE] and not last_circle:
                    break
                last_circle = state.buttons[PS5Button.CIRCLE]
                
                # Enregistre la frame
                frame = {
                    'time': current_time,
                    'buttons': {},
                    'joysticks': {},
                    'triggers': {}
                }
                
                # Boutons (sauf CIRCLE et TRIANGLE qui sont des commandes)
                for button in PS5Button:
                    if button not in [PS5Button.CIRCLE, PS5Button.TRIANGLE, PS5Button.PS]:
                        if state.buttons[button]:
                            frame['buttons'][button.name] = True
                
                # Joysticks
                js = state.joysticks
                if abs(js.left_x) > 0.05 or abs(js.left_y) > 0.05:
                    frame['joysticks']['left'] = {'x': round(js.left_x, 3), 'y': round(js.left_y, 3)}
                if abs(js.right_x) > 0.05 or abs(js.right_y) > 0.05:
                    frame['joysticks']['right'] = {'x': round(js.right_x, 3), 'y': round(js.right_y, 3)}
                
                # Triggers
                tr = state.triggers
                if tr.l2 > 0.05:
                    frame['triggers']['l2'] = round(tr.l2, 3)
                if tr.r2 > 0.05:
                    frame['triggers']['r2'] = round(tr.r2, 3)
                
                # Ajoute la frame si elle contient des inputs
                if frame['buttons'] or frame['joysticks'] or frame['triggers']:
                    recording.append(frame)
                    
                    # Affiche un indicateur
                    if int(time.time() * 2) % 2 == 0:
                        print(f"🔴 REC [{current_time:.1f}s] - {len(recording)} frames", end='\r')
                    else:
                        print(f"   REC [{current_time:.1f}s] - {len(recording)} frames", end='\r')
                
                time.sleep(0.016)  # ~60 FPS
        
        except KeyboardInterrupt:
            print("\n⚠️  Interruption")
        
        finally:
            controller.close()
        
        duration = recording[-1]['time'] if recording else 0
        print(f"\n\n⏹️  Enregistrement terminé!")
        print(f"   Durée: {duration:.2f}s")
        print(f"   Frames: {len(recording)}")
        
        # Sauvegarde
        if recording:
            macro_data = {
                'name': name,
                'version': '1.0',
                'date': datetime.now().isoformat(),
                'duration': duration,
                'frames': recording
            }
            
            filename = os.path.join(self.macros_dir, f"{name}.json")
            with open(filename, 'w') as f:
                json.dump(macro_data, f, indent=2)
            
            print(f"💾 Macro sauvegardée: {filename}")
            self.macros[name] = macro_data
            return name
        else:
            print("⚠️  Aucune frame enregistrée!")
            return None
    
    def load_macros(self):
        """Charge toutes les macros disponibles"""
        self.macros = {}
        macro_files = glob.glob(os.path.join(self.macros_dir, "*.json"))
        
        for filepath in macro_files:
            try:
                with open(filepath, 'r') as f:
                    data = json.load(f)
                    name = data.get('name', os.path.basename(filepath).replace('.json', ''))
                    self.macros[name] = data
            except Exception as e:
                print(f"⚠️  Erreur lors du chargement de {filepath}: {e}")
        
        return self.macros
    
    def list_macros(self):
        """Liste toutes les macros disponibles"""
        self.load_macros()
        
        if not self.macros:
            print("\n📂 Aucune macro trouvée")
            print("Créez-en une avec l'option 1 (Enregistrer)")
            return []
        
        print("\n📂 MACROS DISPONIBLES")
        print("="*60)
        
        for i, (name, data) in enumerate(self.macros.items(), 1):
            duration = data.get('duration', 0)
            frames = len(data.get('frames', []))
            date = data.get('date', 'N/A')
            if date != 'N/A':
                date = datetime.fromisoformat(date).strftime('%d/%m/%Y %H:%M')
            
            print(f"\n{i}. {name}")
            print(f"   Durée: {duration:.2f}s | Frames: {frames} | Créé: {date}")
        
        print("\n" + "="*60)
        return list(self.macros.keys())
    
    def play_macro(self, name, loop=False, visual=True):
        """
        Rejoue une macro
        
        Args:
            name: Nom de la macro
            loop: Si True, rejoue en boucle
            visual: Si True, affiche les inputs
        """
        if name not in self.macros:
            self.load_macros()
            if name not in self.macros:
                print(f"❌ Macro '{name}' introuvable!")
                return
        
        macro = self.macros[name]
        frames = macro['frames']
        duration = macro['duration']
        
        print(f"\n▶️  LECTURE: {name}")
        print(f"   Durée: {duration:.2f}s | Frames: {len(frames)}")
        if loop:
            print("   Mode: BOUCLE (Ctrl+C pour arrêter)")
        print()
        
        iteration = 0
        
        try:
            while True:
                iteration += 1
                if loop:
                    print(f"\n🔄 Itération {iteration}")
                
                start_time = time.time()
                
                for frame in frames:
                    # Attend le bon timing
                    target_time = start_time + frame['time']
                    while time.time() < target_time:
                        time.sleep(0.001)
                    
                    if visual:
                        # Affiche les inputs
                        outputs = []
                        
                        if frame.get('buttons'):
                            btn_str = ', '.join(frame['buttons'].keys())
                            outputs.append(f"🎮 {btn_str}")
                        
                        if 'left' in frame.get('joysticks', {}):
                            js = frame['joysticks']['left']
                            outputs.append(f"🕹️L({js['x']:+.2f},{js['y']:+.2f})")
                        
                        if 'right' in frame.get('joysticks', {}):
                            js = frame['joysticks']['right']
                            outputs.append(f"🕹️R({js['x']:+.2f},{js['y']:+.2f})")
                        
                        if frame.get('triggers'):
                            tr = frame['triggers']
                            if 'l2' in tr:
                                outputs.append(f"L2:{tr['l2']:.2f}")
                            if 'r2' in tr:
                                outputs.append(f"R2:{tr['r2']:.2f}")
                        
                        if outputs:
                            elapsed = time.time() - start_time
                            print(f"[{elapsed:5.2f}s] " + " | ".join(outputs))
                
                if not loop:
                    break
                
                # Petite pause entre les itérations
                time.sleep(0.5)
        
        except KeyboardInterrupt:
            print("\n⏹️  Lecture arrêtée")
        
        print(f"\n✅ Terminé! ({iteration} lecture(s))")


def main():
    """Interface principale"""
    player = MacroPlayer()
    
    print("""
╔══════════════════════════════════════════════════════════╗
║          🎮  MACRO PLAYER - PS5 CONTROLLER              ║
║                                                          ║
║  Enregistrez et rejouez des séquences automatiquement   ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    while True:
        print("\n" + "="*60)
        print("MENU PRINCIPAL")
        print("="*60)
        print("\n1. 🔴 Enregistrer une nouvelle macro")
        print("2. ▶️  Rejouer une macro (une fois)")
        print("3. 🔄 Rejouer une macro en BOUCLE")
        print("4. 📂 Lister toutes les macros")
        print("5. ❌ Quitter")
        print()
        
        try:
            choice = input("Votre choix: ").strip()
            
            if choice == "1":
                # Enregistrement
                name = player.record_macro()
                if name:
                    play = input("\n▶️  Voulez-vous rejouer maintenant? (o/n): ").lower()
                    if play == 'o':
                        player.play_macro(name)
            
            elif choice == "2":
                # Lecture simple
                macros = player.list_macros()
                if macros:
                    print("\nQuelle macro voulez-vous jouer?")
                    try:
                        idx = int(input("Numéro: ")) - 1
                        if 0 <= idx < len(macros):
                            player.play_macro(macros[idx])
                        else:
                            print("❌ Numéro invalide!")
                    except ValueError:
                        print("❌ Entrée invalide!")
            
            elif choice == "3":
                # Lecture en boucle
                macros = player.list_macros()
                if macros:
                    print("\nQuelle macro voulez-vous jouer en boucle?")
                    try:
                        idx = int(input("Numéro: ")) - 1
                        if 0 <= idx < len(macros):
                            player.play_macro(macros[idx], loop=True)
                        else:
                            print("❌ Numéro invalide!")
                    except ValueError:
                        print("❌ Entrée invalide!")
            
            elif choice == "4":
                # Liste
                player.list_macros()
            
            elif choice == "5":
                # Quitter
                print("\n👋 Au revoir!")
                break
            
            else:
                print("❌ Choix invalide!")
        
        except KeyboardInterrupt:
            print("\n\n👋 Au revoir!")
            break
        except Exception as e:
            print(f"\n❌ Erreur: {e}")


if __name__ == "__main__":
    main()
