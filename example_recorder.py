#!/usr/bin/env python3
"""
Exemple d'enregistrement et replay des inputs de la manette
Utile pour créer des macros ou automatiser des séquences
"""

from ps5_controller import PS5ControllerSimple, PS5Button
import json
import time
from datetime import datetime


class InputRecorder:
    """Enregistre les inputs de la manette"""
    
    def __init__(self):
        self.recording = []
        self.start_time = None
    
    def start(self):
        """Démarre l'enregistrement"""
        self.recording = []
        self.start_time = time.time()
        print("🔴 Enregistrement démarré!")
    
    def record_state(self, state):
        """Enregistre l'état actuel"""
        if self.start_time is None:
            return
        
        timestamp = time.time() - self.start_time
        
        # Enregistre seulement les inputs actifs pour économiser de l'espace
        frame = {
            'time': timestamp,
            'buttons': {},
            'joysticks': {},
            'triggers': {}
        }
        
        # Boutons pressés
        for button, pressed in state.buttons.items():
            if pressed:
                frame['buttons'][button.name] = True
        
        # Joysticks (seulement si bougés)
        js = state.joysticks
        if abs(js.left_x) > 0.01 or abs(js.left_y) > 0.01:
            frame['joysticks']['left'] = {'x': js.left_x, 'y': js.left_y}
        if abs(js.right_x) > 0.01 or abs(js.right_y) > 0.01:
            frame['joysticks']['right'] = {'x': js.right_x, 'y': js.right_y}
        
        # Triggers (seulement si pressées)
        if state.triggers.l2 > 0.01:
            frame['triggers']['l2'] = state.triggers.l2
        if state.triggers.r2 > 0.01:
            frame['triggers']['r2'] = state.triggers.r2
        
        # N'enregistre que si il y a des inputs
        if frame['buttons'] or frame['joysticks'] or frame['triggers']:
            self.recording.append(frame)
    
    def stop(self):
        """Arrête l'enregistrement"""
        duration = time.time() - self.start_time if self.start_time else 0
        self.start_time = None
        print(f"⏹️  Enregistrement arrêté! Durée: {duration:.2f}s, Frames: {len(self.recording)}")
        return self.recording
    
    def save(self, filename):
        """Sauvegarde l'enregistrement dans un fichier"""
        data = {
            'version': '1.0',
            'date': datetime.now().isoformat(),
            'duration': self.recording[-1]['time'] if self.recording else 0,
            'frames': self.recording
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"💾 Enregistrement sauvegardé: {filename}")
    
    def load(self, filename):
        """Charge un enregistrement depuis un fichier"""
        with open(filename, 'r') as f:
            data = json.load(f)
        
        self.recording = data['frames']
        print(f"📂 Enregistrement chargé: {filename}")
        print(f"   Durée: {data['duration']:.2f}s, Frames: {len(self.recording)}")
        return self.recording


def record_session():
    """Session d'enregistrement"""
    print("\n🎮 ENREGISTREUR D'INPUTS PS5")
    print("="*50)
    print("\nCommandes:")
    print("  SHARE: Démarre/arrête l'enregistrement")
    print("  OPTIONS: Sauvegarde l'enregistrement")
    print("  PS: Quitte")
    print()
    
    controller = PS5ControllerSimple(deadzone=0.15)
    
    if not controller.joystick:
        print("❌ Pas de manette détectée!")
        return
    
    recorder = InputRecorder()
    is_recording = False
    last_share = False
    last_options = False
    
    try:
        while True:
            state = controller.update()
            
            # Quitter
            if state.buttons[PS5Button.PS]:
                break
            
            # Démarre/arrête l'enregistrement avec SHARE
            if state.buttons[PS5Button.SHARE] and not last_share:
                if not is_recording:
                    recorder.start()
                    is_recording = True
                else:
                    recorder.stop()
                    is_recording = False
            last_share = state.buttons[PS5Button.SHARE]
            
            # Sauvegarde avec OPTIONS
            if state.buttons[PS5Button.OPTIONS] and not last_options:
                if recorder.recording:
                    filename = f"recording_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
                    recorder.save(filename)
                else:
                    print("⚠️  Rien à sauvegarder!")
            last_options = state.buttons[PS5Button.OPTIONS]
            
            # Enregistre l'état si en cours d'enregistrement
            if is_recording:
                recorder.record_state(state)
                
                # Affiche un indicateur
                if int(time.time() * 2) % 2 == 0:
                    print("🔴 REC", end='\r')
                else:
                    print("    ", end='\r')
            
            time.sleep(0.016)  # ~60 FPS
    
    except KeyboardInterrupt:
        print("\n⚠️  Interruption")
    
    finally:
        controller.close()
        print("\n✅ Terminé!")


def replay_session():
    """Rejoue un enregistrement"""
    print("\n📼 REPLAY D'INPUTS PS5")
    print("="*50)
    
    # Liste les fichiers disponibles
    import glob
    recordings = glob.glob("recording_*.json")
    
    if not recordings:
        print("\n❌ Aucun enregistrement trouvé!")
        print("Lancez d'abord une session d'enregistrement.")
        return
    
    print("\nEnregistrements disponibles:")
    for i, rec in enumerate(recordings, 1):
        print(f"  {i}. {rec}")
    
    try:
        choice = int(input("\nChoisissez un enregistrement (numéro): ")) - 1
        filename = recordings[choice]
    except (ValueError, IndexError):
        print("❌ Choix invalide!")
        return
    
    recorder = InputRecorder()
    recording = recorder.load(filename)
    
    print(f"\n▶️  Lecture de l'enregistrement...")
    print("(Les inputs s'afficheront comme si vous les jouiez)\n")
    
    start_time = time.time()
    
    for frame in recording:
        # Attend le bon timing
        while time.time() - start_time < frame['time']:
            time.sleep(0.001)
        
        # Affiche les inputs
        output = []
        
        if frame['buttons']:
            buttons = ', '.join(frame['buttons'].keys())
            output.append(f"Boutons: {buttons}")
        
        if 'left' in frame.get('joysticks', {}):
            js = frame['joysticks']['left']
            output.append(f"JS-G: ({js['x']:+.2f}, {js['y']:+.2f})")
        
        if 'right' in frame.get('joysticks', {}):
            js = frame['joysticks']['right']
            output.append(f"JS-D: ({js['x']:+.2f}, {js['y']:+.2f})")
        
        if frame.get('triggers', {}):
            tr = frame['triggers']
            if 'l2' in tr:
                output.append(f"L2: {tr['l2']:.2f}")
            if 'r2' in tr:
                output.append(f"R2: {tr['r2']:.2f}")
        
        if output:
            print(f"[{frame['time']:.2f}s] " + " | ".join(output))
    
    print("\n✅ Lecture terminée!")


def main():
    print("\n🎮 SDK PS5 - Enregistreur/Lecteur d'inputs")
    print("="*50)
    print("\nQue voulez-vous faire?")
    print("  1. Enregistrer une session")
    print("  2. Rejouer un enregistrement")
    print("  3. Quitter")
    
    try:
        choice = input("\nVotre choix: ")
        
        if choice == "1":
            record_session()
        elif choice == "2":
            replay_session()
        elif choice == "3":
            print("👋 Au revoir!")
        else:
            print("❌ Choix invalide!")
    
    except KeyboardInterrupt:
        print("\n👋 Au revoir!")


if __name__ == "__main__":
    main()
