#!/usr/bin/env python3
"""
Exemple basique d'utilisation du SDK PS5 Controller
Affiche tous les inputs de la manette en temps réel
"""

from ps5_controller import PS5Controller, PS5Button
import sys


def main():
    # Crée une instance du contrôleur
    controller = PS5Controller(deadzone=0.15)
    
    if not controller.is_connected():
        print("❌ Pas de manette détectée!")
        sys.exit(1)
    
    # Enregistre les callbacks pour tous les boutons
    @controller.on_button_press(PS5Button.CROSS)
    def on_cross(state):
        print("❌ Bouton X (CROSS) pressé!")
    
    @controller.on_button_press(PS5Button.CIRCLE)
    def on_circle(state):
        print("⭕ Bouton O (CIRCLE) pressé!")
    
    @controller.on_button_press(PS5Button.SQUARE)
    def on_square(state):
        print("⬜ Bouton □ (SQUARE) pressé!")
    
    @controller.on_button_press(PS5Button.TRIANGLE)
    def on_triangle(state):
        print("🔺 Bouton △ (TRIANGLE) pressé!")
    
    @controller.on_button_press(PS5Button.L1)
    def on_l1(state):
        print("🔘 Bouton L1 pressé!")
    
    @controller.on_button_press(PS5Button.R1)
    def on_r1(state):
        print("🔘 Bouton R1 pressé!")
    
    @controller.on_button_press(PS5Button.L3)
    def on_l3(state):
        print("🕹️  Joystick gauche cliqué!")
    
    @controller.on_button_press(PS5Button.R3)
    def on_r3(state):
        print("🕹️  Joystick droit cliqué!")
    
    @controller.on_button_press(PS5Button.SHARE)
    def on_share(state):
        print("📤 Bouton SHARE pressé!")
    
    @controller.on_button_press(PS5Button.OPTIONS)
    def on_options(state):
        print("⚙️  Bouton OPTIONS pressé!")
    
    @controller.on_button_press(PS5Button.PS)
    def on_ps(state):
        print("🎮 Bouton PS pressé!")
    
    @controller.on_button_press(PS5Button.TOUCHPAD)
    def on_touchpad(state):
        print("👆 Touchpad pressé!")
    
    # D-Pad
    @controller.on_button_press(PS5Button.DPAD_UP)
    def on_dpad_up(state):
        print("⬆️  D-Pad HAUT")
    
    @controller.on_button_press(PS5Button.DPAD_DOWN)
    def on_dpad_down(state):
        print("⬇️  D-Pad BAS")
    
    @controller.on_button_press(PS5Button.DPAD_LEFT)
    def on_dpad_left(state):
        print("⬅️  D-Pad GAUCHE")
    
    @controller.on_button_press(PS5Button.DPAD_RIGHT)
    def on_dpad_right(state):
        print("➡️  D-Pad DROITE")
    
    # Callback pour l'état complet (affiché toutes les secondes environ)
    frame_count = 0
    
    @controller.on_state_update
    def on_state_update(state):
        nonlocal frame_count
        frame_count += 1
        
        # Affiche l'état tous les 60 frames
        if frame_count % 60 == 0:
            js = state.joysticks
            tr = state.triggers
            
            print("\n" + "="*60)
            print("📊 État de la manette:")
            print(f"   Joystick Gauche:  X={js.left_x:+.2f}  Y={js.left_y:+.2f}")
            print(f"   Joystick Droit:   X={js.right_x:+.2f}  Y={js.right_y:+.2f}")
            print(f"   Triggers:         L2={tr.l2:.2f}  R2={tr.r2:.2f}")
            print("="*60 + "\n")
    
    # Lance la boucle principale
    print("\n🎮 Exemple basique du SDK PS5 Controller")
    print("Utilisez votre manette pour tester les inputs")
    print("Appuyez sur OPTIONS + PS pour quitter\n")
    
    controller.run(fps=60)


if __name__ == "__main__":
    main()
