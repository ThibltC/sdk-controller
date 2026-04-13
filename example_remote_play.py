#!/usr/bin/env python3
"""
Exemple d'utilisation du SDK avec PS Remote Play
Ajoute des fonctionnalités supplémentaires pendant que vous jouez:
- Compteur de pressions de boutons
- Détection de combos
- Statistiques de jeu
- Notifications personnalisées
"""

from ps5_controller import PS5Controller, PS5Button
from collections import defaultdict
from datetime import datetime
import time


class GameStats:
    """Collecte des statistiques de jeu"""
    
    def __init__(self):
        self.button_presses = defaultdict(int)
        self.session_start = datetime.now()
        self.last_button_time = {}
        self.combos_detected = []
        
        # Configuration des combos (séquences de boutons)
        self.combo_patterns = {
            "Hadouken": [PS5Button.DPAD_DOWN, PS5Button.DPAD_RIGHT, PS5Button.SQUARE],
            "Shoryuken": [PS5Button.DPAD_RIGHT, PS5Button.DPAD_DOWN, PS5Button.DPAD_RIGHT, PS5Button.TRIANGLE],
            "Ultimate": [PS5Button.L1, PS5Button.R1, PS5Button.TRIANGLE],
        }
        self.current_sequence = []
        self.combo_timeout = 1.0  # 1 seconde entre les boutons
    
    def record_button(self, button):
        """Enregistre une pression de bouton"""
        self.button_presses[button] += 1
        self.last_button_time[button] = time.time()
        
        # Détection de combos
        self._check_combo(button)
    
    def _check_combo(self, button):
        """Vérifie si un combo est en cours"""
        current_time = time.time()
        
        # Réinitialise la séquence si timeout
        if self.current_sequence:
            last_time = self.last_button_time.get(self.current_sequence[-1], 0)
            if current_time - last_time > self.combo_timeout:
                self.current_sequence = []
        
        # Ajoute le bouton à la séquence
        self.current_sequence.append(button)
        
        # Limite la taille de la séquence
        if len(self.current_sequence) > 5:
            self.current_sequence.pop(0)
        
        # Vérifie tous les combos
        for combo_name, pattern in self.combo_patterns.items():
            if self._matches_pattern(pattern):
                self.combos_detected.append({
                    'name': combo_name,
                    'time': datetime.now()
                })
                self.current_sequence = []
                return combo_name
        
        return None
    
    def _matches_pattern(self, pattern):
        """Vérifie si la séquence actuelle correspond à un pattern"""
        if len(self.current_sequence) < len(pattern):
            return False
        
        # Vérifie les derniers boutons
        recent = self.current_sequence[-len(pattern):]
        return recent == pattern
    
    def get_session_duration(self):
        """Retourne la durée de la session"""
        duration = datetime.now() - self.session_start
        return duration.total_seconds()
    
    def print_stats(self):
        """Affiche les statistiques"""
        print("\n" + "="*60)
        print("📊 STATISTIQUES DE JEU")
        print("="*60)
        
        duration = self.get_session_duration()
        minutes = int(duration // 60)
        seconds = int(duration % 60)
        
        print(f"\n⏱️  Durée de session: {minutes}m {seconds}s")
        
        print("\n🎮 Pressions de boutons:")
        if self.button_presses:
            sorted_buttons = sorted(
                self.button_presses.items(), 
                key=lambda x: x[1], 
                reverse=True
            )
            for button, count in sorted_buttons[:10]:
                print(f"   {button.name:15} : {count:4} fois")
        else:
            print("   Aucune pression enregistrée")
        
        print(f"\n⚡ Combos détectés: {len(self.combos_detected)}")
        if self.combos_detected:
            combo_counts = defaultdict(int)
            for combo in self.combos_detected:
                combo_counts[combo['name']] += 1
            
            for name, count in combo_counts.items():
                print(f"   {name}: {count} fois")
        
        # APM (Actions Par Minute)
        if duration > 0:
            total_actions = sum(self.button_presses.values())
            apm = (total_actions / duration) * 60
            print(f"\n📈 APM (Actions Par Minute): {apm:.1f}")
        
        print("="*60 + "\n")


def main():
    print("🎮 SDK PS5 - Mode PS Remote Play")
    print("="*60)
    print("\nCe programme tourne EN PARALLÈLE de PS Remote Play")
    print("Il enregistre vos statistiques et détecte des combos!")
    print()
    print("Combos configurés:")
    print("  • Hadouken:   ⬇️ ➡️ □")
    print("  • Shoryuken:  ➡️ ⬇️ ➡️ △")
    print("  • Ultimate:   L1 + R1 + △")
    print()
    print("Commandes:")
    print("  • TOUCHPAD: Affiche les statistiques")
    print("  • OPTIONS + PS: Quitte")
    print()
    
    input("Connectez votre manette et lancez PS Remote Play, puis appuyez sur ENTRÉE...")
    
    controller = PS5Controller(deadzone=0.15)
    
    if not controller.is_connected():
        print("❌ Pas de manette détectée!")
        return
    
    stats = GameStats()
    last_touchpad = False
    
    # Callbacks pour tous les boutons
    def make_button_callback(button):
        def callback(state):
            stats.record_button(button)
            
            # Vérifie les combos
            combo = stats._check_combo(button)
            if combo:
                print(f"\n🔥 COMBO DÉTECTÉ: {combo} 🔥\n")
        return callback
    
    # Enregistre les callbacks pour tous les boutons
    for button in PS5Button:
        controller.on_button_press(button)(make_button_callback(button))
    
    # Callback spécial pour le touchpad (affiche les stats)
    @controller.on_button_press(PS5Button.TOUCHPAD)
    def on_touchpad(state):
        stats.print_stats()
    
    # Callback pour les mises à jour (affiche les infos en temps réel)
    frame_count = [0]
    
    @controller.on_state_update
    def on_update(state):
        frame_count[0] += 1
        
        # Affiche les infos toutes les 5 secondes
        if frame_count[0] % 300 == 0:  # 300 frames à 60 FPS = 5 secondes
            duration = stats.get_session_duration()
            total = sum(stats.button_presses.values())
            print(f"⏱️  Session: {int(duration//60)}m {int(duration%60)}s | " +
                  f"Actions: {total} | " +
                  f"Combos: {len(stats.combos_detected)}")
    
    print("\n✅ Surveillance démarrée!")
    print("Jouez normalement sur PS Remote Play, les stats s'accumulent...\n")
    
    try:
        controller.run(fps=60)
    except KeyboardInterrupt:
        print("\n⚠️  Interruption")
    finally:
        # Affiche les stats finales
        print("\n🏁 Session terminée!")
        stats.print_stats()
        
        # Propose de sauvegarder
        save = input("Sauvegarder les stats dans un fichier? (o/n): ")
        if save.lower() == 'o':
            filename = f"stats_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
            with open(filename, 'w') as f:
                # Redirige la sortie vers le fichier
                import sys
                old_stdout = sys.stdout
                sys.stdout = f
                stats.print_stats()
                sys.stdout = old_stdout
            print(f"💾 Stats sauvegardées: {filename}")


if __name__ == "__main__":
    main()
