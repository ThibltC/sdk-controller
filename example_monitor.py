#!/usr/bin/env python3
"""
Moniteur en temps réel des inputs de la manette PS5
Affiche une interface visuelle des inputs dans le terminal
"""

from ps5_controller import PS5ControllerSimple, PS5Button
import time
import os


def clear():
    """Efface l'écran"""
    os.system('clear' if os.name != 'nt' else 'cls')


def draw_joystick(x, y, label):
    """Dessine un joystick en ASCII art"""
    # Grille 7x7
    grid = [[" " for _ in range(7)] for _ in range(7)]
    
    # Position du curseur (0,0 = centre)
    px = int(x * 3) + 3
    py = int(y * 3) + 3
    px = max(0, min(6, px))
    py = max(0, min(6, py))
    
    # Place le curseur
    grid[py][px] = "●"
    
    # Dessine le joystick
    lines = [
        f"  {label}",
        "  ┌─────┐",
    ]
    for row in grid:
        lines.append("  │" + "".join(row) + "│")
    lines.append("  └─────┘")
    
    return lines


def draw_trigger(value, label):
    """Dessine une gâchette"""
    filled = int(value * 10)
    bar = "█" * filled + "░" * (10 - filled)
    return f"{label} [{bar}] {value:.2f}"


def draw_button(name, pressed):
    """Dessine un bouton"""
    if pressed:
        return f"[{name}]"
    return f" {name} "


def main():
    controller = PS5ControllerSimple(deadzone=0.1)
    
    if not controller.joystick:
        print("❌ Pas de manette détectée!")
        return
    
    print("🎮 Moniteur d'inputs PS5")
    print("Appuyez sur le bouton PS pour quitter...")
    time.sleep(2)
    
    try:
        while True:
            state = controller.update()
            
            if state.buttons[PS5Button.PS]:
                break
            
            clear()
            
            print("╔═══════════════════════════════════════════════════════════╗")
            print("║           🎮  MONITEUR PS5 DUALSENSE CONTROLLER          ║")
            print("╚═══════════════════════════════════════════════════════════╝")
            print()
            
            # Boutons supérieurs
            print("  Boutons:")
            print("    " + draw_button("△", state.buttons[PS5Button.TRIANGLE]))
            print("  " + draw_button("□", state.buttons[PS5Button.SQUARE]) + 
                  "     " + draw_button("○", state.buttons[PS5Button.CIRCLE]))
            print("    " + draw_button("✕", state.buttons[PS5Button.CROSS]))
            print()
            
            # Gâchettes
            print("  Gâchettes:")
            print("    " + draw_trigger(state.triggers.l2, "L2"))
            print("    " + draw_trigger(state.triggers.r2, "R2"))
            print()
            
            # Boutons L1/R1
            l1 = "●" if state.buttons[PS5Button.L1] else "○"
            r1 = "●" if state.buttons[PS5Button.R1] else "○"
            print(f"  L1 {l1}                                      {r1} R1")
            print()
            
            # Joysticks
            left_js = draw_joystick(state.joysticks.left_x, state.joysticks.left_y, "Gauche")
            right_js = draw_joystick(state.joysticks.right_x, state.joysticks.right_y, "Droit")
            
            for left_line, right_line in zip(left_js, right_js):
                print(left_line + "    " + right_line)
            
            print()
            
            # Joystick clicks
            l3 = "●" if state.buttons[PS5Button.L3] else "○"
            r3 = "●" if state.buttons[PS5Button.R3] else "○"
            print(f"    L3 {l3}                            {r3} R3")
            print()
            
            # D-Pad
            print("  D-Pad:")
            up = "▲" if state.buttons[PS5Button.DPAD_UP] else "△"
            down = "▼" if state.buttons[PS5Button.DPAD_DOWN] else "▽"
            left = "◀" if state.buttons[PS5Button.DPAD_LEFT] else "◁"
            right = "▶" if state.buttons[PS5Button.DPAD_RIGHT] else "▷"
            
            print(f"      {up}")
            print(f"    {left} ● {right}")
            print(f"      {down}")
            print()
            
            # Boutons système
            share = "●" if state.buttons[PS5Button.SHARE] else "○"
            options = "●" if state.buttons[PS5Button.OPTIONS] else "○"
            ps = "●" if state.buttons[PS5Button.PS] else "○"
            touchpad = "●" if state.buttons[PS5Button.TOUCHPAD] else "○"
            
            print(f"  SHARE {share}    PS {ps}    OPTIONS {options}    TOUCHPAD {touchpad}")
            print()
            
            # Valeurs numériques
            print("─" * 60)
            print(f"  Joystick G: X={state.joysticks.left_x:+.3f}  Y={state.joysticks.left_y:+.3f}")
            print(f"  Joystick D: X={state.joysticks.right_x:+.3f}  Y={state.joysticks.right_y:+.3f}")
            print(f"  Triggers:   L2={state.triggers.l2:.3f}  R2={state.triggers.r2:.3f}")
            
            time.sleep(0.033)  # ~30 FPS
    
    except KeyboardInterrupt:
        pass
    
    finally:
        controller.close()
        clear()
        print("✅ Moniteur arrêté")


if __name__ == "__main__":
    main()
