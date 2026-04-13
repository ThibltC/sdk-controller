#!/usr/bin/env python3
"""
Exemple de mini-jeu utilisant la manette PS5
Contrôlez un personnage avec les joysticks
"""

from ps5_controller import PS5ControllerSimple, PS5Button
import time
import os


def clear_screen():
    """Efface l'écran du terminal"""
    os.system('clear' if os.name != 'nt' else 'cls')


def main():
    print("🎮 Mini-jeu avec manette PS5")
    print("Utilisez le joystick gauche pour déplacer le personnage")
    print("Appuyez sur X pour sauter")
    print("Appuyez sur le bouton PS pour quitter\n")
    time.sleep(2)
    
    controller = PS5ControllerSimple(deadzone=0.2)
    
    if not controller.joystick:
        print("❌ Pas de manette détectée!")
        return
    
    # Position du joueur
    player_x = 10
    player_y = 10
    speed = 0.5
    
    # Zones de jeu
    width = 30
    height = 15
    
    try:
        while True:
            state = controller.update()
            
            # Quitter avec le bouton PS
            if state.buttons[PS5Button.PS]:
                break
            
            # Déplacement avec le joystick gauche
            js = state.joysticks
            player_x += js.left_x * speed
            player_y += js.left_y * speed
            
            # Limites de l'écran
            player_x = max(0, min(width - 1, player_x))
            player_y = max(0, min(height - 1, player_y))
            
            # Affichage
            clear_screen()
            
            print("🎮 MINI-JEU PS5 CONTROLLER")
            print(f"Position: X={player_x:.1f}, Y={player_y:.1f}")
            print("-" * (width + 2))
            
            # Dessine le terrain
            for y in range(height):
                line = "|"
                for x in range(width):
                    # Place le joueur
                    if abs(x - player_x) < 0.5 and abs(y - player_y) < 0.5:
                        if state.buttons[PS5Button.CROSS]:
                            line += "🚀"  # Saute avec X
                        else:
                            line += "🎮"  # Personnage normal
                    else:
                        line += " "
                line += "|"
                print(line)
            
            print("-" * (width + 2))
            
            # Affiche les infos des triggers et autres boutons
            info = []
            if state.triggers.l2 > 0.1:
                info.append(f"L2={state.triggers.l2:.1f}")
            if state.triggers.r2 > 0.1:
                info.append(f"R2={state.triggers.r2:.1f}")
            if state.buttons[PS5Button.L1]:
                info.append("L1")
            if state.buttons[PS5Button.R1]:
                info.append("R1")
            
            if info:
                print("Inputs: " + " | ".join(info))
            
            print("\nAppuyez sur PS pour quitter")
            
            time.sleep(0.033)  # ~30 FPS
    
    except KeyboardInterrupt:
        print("\n⚠️  Interruption")
    
    finally:
        controller.close()
        clear_screen()
        print("✅ Merci d'avoir joué!")


if __name__ == "__main__":
    main()
