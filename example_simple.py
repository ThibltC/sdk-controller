#!/usr/bin/env python3
"""
Exemple avec la version simple du SDK
Permet d'intégrer facilement dans votre propre boucle de jeu
"""

from ps5_controller import PS5ControllerSimple, PS5Button
import time


def main():
    print("🎮 Exemple Simple - Boucle personnalisée\n")
    
    controller = PS5ControllerSimple(deadzone=0.15)
    
    if not controller.joystick:
        print("❌ Pas de manette détectée!")
        return
    
    print("✅ Manette connectée!")
    print("Appuyez sur le bouton PS pour quitter\n")
    
    try:
        # Votre boucle de jeu personnalisée
        while True:
            # Récupère l'état actuel
            state = controller.update()
            
            # Vérifie le bouton PS pour quitter
            if state.buttons[PS5Button.PS]:
                print("\n👋 Arrêt...")
                break
            
            # Affiche les joysticks si ils bougent
            js = state.joysticks
            if abs(js.left_x) > 0 or abs(js.left_y) > 0:
                print(f"🕹️  Joystick Gauche: X={js.left_x:+.2f}, Y={js.left_y:+.2f}")
            
            if abs(js.right_x) > 0 or abs(js.right_y) > 0:
                print(f"🕹️  Joystick Droit: X={js.right_x:+.2f}, Y={js.right_y:+.2f}")
            
            # Affiche les triggers si pressées
            tr = state.triggers
            if tr.l2 > 0.1:
                print(f"🎯 L2: {tr.l2:.2f}")
            if tr.r2 > 0.1:
                print(f"🎯 R2: {tr.r2:.2f}")
            
            # Affiche les boutons pressés
            if state.buttons[PS5Button.CROSS]:
                print("❌ X")
            if state.buttons[PS5Button.CIRCLE]:
                print("⭕ O")
            if state.buttons[PS5Button.SQUARE]:
                print("⬜ □")
            if state.buttons[PS5Button.TRIANGLE]:
                print("🔺 △")
            
            # Petite pause pour ne pas surcharger le CPU
            time.sleep(0.016)  # ~60 FPS
    
    except KeyboardInterrupt:
        print("\n⚠️  Interruption")
    
    finally:
        controller.close()
        print("✅ Fermé proprement")


if __name__ == "__main__":
    main()
