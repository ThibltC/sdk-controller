#!/usr/bin/env python3
"""
Script de test pour vérifier que votre manette PS5 est bien détectée
"""

import pygame
import sys

def main():
    print("🔍 Détection de manettes...\n")
    
    pygame.init()
    pygame.joystick.init()
    
    joystick_count = pygame.joystick.get_count()
    
    if joystick_count == 0:
        print("❌ Aucune manette détectée!")
        print("\nVérifiez que votre manette PS5 est bien connectée:")
        print("  • En Bluetooth: Maintenez PS + SHARE pendant 3 secondes")
        print("  • En USB: Branchez le câble USB-C")
        print("\nPuis relancez ce script.")
        sys.exit(1)
    
    print(f"✅ {joystick_count} manette(s) détectée(s)\n")
    
    for i in range(joystick_count):
        joystick = pygame.joystick.Joystick(i)
        joystick.init()
        
        print(f"Manette #{i}:")
        print(f"  Nom: {joystick.get_name()}")
        print(f"  Boutons: {joystick.get_numbuttons()}")
        print(f"  Axes: {joystick.get_numaxes()}")
        print(f"  Chapeaux: {joystick.get_numhats()}")
        
        name = joystick.get_name().lower()
        if "dualsense" in name or "ps5" in name:
            print("  Type: ✅ Manette PS5 (DualSense)")
        else:
            print("  Type: ⚠️  Autre manette (le SDK devrait fonctionner)")
        
        print()
    
    print("✅ Votre système peut détecter les manettes!")
    print("Vous pouvez maintenant utiliser les exemples du SDK.")
    print("\nEssayez:")
    print("  python3 example_basic.py")
    
    pygame.quit()

if __name__ == "__main__":
    main()
