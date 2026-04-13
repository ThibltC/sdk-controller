#!/usr/bin/env python3
"""
Script de test simple pour envoyer des inputs
Utilisez ce fichier pour tester si l'envoi d'inputs fonctionne
"""

from virtual_controller import VirtualController
import time


def test_boutons_simples():
    """Test basique des boutons"""
    print("\n🧪 Test 1: Boutons simples")
    print("="*60)
    
    with VirtualController(backend='visual') as controller:
        print("\nAppui sur CROSS...")
        controller.tap('CROSS', duration=0.2)
        time.sleep(0.5)
        
        print("\nAppui sur CIRCLE...")
        controller.tap('CIRCLE', duration=0.2)
        time.sleep(0.5)
        
        print("\nAppui sur TRIANGLE...")
        controller.tap('TRIANGLE', duration=0.2)
        time.sleep(0.5)
        
        print("\nAppui sur SQUARE...")
        controller.tap('SQUARE', duration=0.2)
    
    print("✅ Test terminé!\n")


def test_joysticks():
    """Test des joysticks"""
    print("\n🧪 Test 2: Joysticks")
    print("="*60)
    
    with VirtualController(backend='visual') as controller:
        print("\nJoystick gauche → Droite")
        controller.set_stick('left', 1.0, 0.0)
        time.sleep(0.5)
        
        print("\nJoystick gauche → Haut")
        controller.set_stick('left', 0.0, -1.0)
        time.sleep(0.5)
        
        print("\nJoystick gauche → Centre")
        controller.set_stick('left', 0.0, 0.0)
        time.sleep(0.5)
        
        print("\nJoystick droit → Rotation complète")
        for angle in range(0, 360, 45):
            import math
            x = math.cos(math.radians(angle))
            y = math.sin(math.radians(angle))
            controller.set_stick('right', x, y)
            time.sleep(0.2)
        
        controller.set_stick('right', 0.0, 0.0)
    
    print("✅ Test terminé!\n")


def test_triggers():
    """Test des gâchettes"""
    print("\n🧪 Test 3: Gâchettes (Triggers)")
    print("="*60)
    
    with VirtualController(backend='visual') as controller:
        print("\nL2: 0% → 100%")
        for i in range(0, 11):
            value = i / 10.0
            controller.set_trigger('l2', value)
            time.sleep(0.1)
        
        controller.set_trigger('l2', 0.0)
        time.sleep(0.3)
        
        print("\nR2: 0% → 100%")
        for i in range(0, 11):
            value = i / 10.0
            controller.set_trigger('r2', value)
            time.sleep(0.1)
        
        controller.set_trigger('r2', 0.0)
    
    print("✅ Test terminé!\n")


def test_combo():
    """Test d'une séquence combo"""
    print("\n🧪 Test 4: Séquence Combo")
    print("="*60)
    
    with VirtualController(backend='visual') as controller:
        print("\nCombo: ↑ ↑ ↓ ↓ ← → ← → B A")
        
        # Konami Code!
        controller.tap('DPAD_UP')
        time.sleep(0.2)
        controller.tap('DPAD_UP')
        time.sleep(0.2)
        controller.tap('DPAD_DOWN')
        time.sleep(0.2)
        controller.tap('DPAD_DOWN')
        time.sleep(0.2)
        controller.tap('DPAD_LEFT')
        time.sleep(0.2)
        controller.tap('DPAD_RIGHT')
        time.sleep(0.2)
        controller.tap('DPAD_LEFT')
        time.sleep(0.2)
        controller.tap('DPAD_RIGHT')
        time.sleep(0.2)
        controller.tap('CIRCLE')  # B
        time.sleep(0.2)
        controller.tap('CROSS')   # A
    
    print("✅ Konami Code entré!\n")


def test_macro_personnalise():
    """Créez votre propre test ici!"""
    print("\n🧪 Test 5: Votre Macro Personnalisé")
    print("="*60)
    print("\n💡 Modifiez cette fonction pour tester vos propres inputs!\n")
    
    with VirtualController(backend='visual') as controller:
        # Exemple: Saut + Attaque
        print("Saut...")
        controller.tap('CROSS', duration=0.3)
        time.sleep(0.2)
        
        print("Attaque en l'air...")
        controller.tap('SQUARE', duration=0.1)
        time.sleep(0.5)
        
        print("Sprint + Direction")
        controller.press('CIRCLE')
        controller.set_stick('left', 1.0, 0.0)
        time.sleep(1.0)
        controller.release('CIRCLE')
        controller.set_stick('left', 0.0, 0.0)
    
    print("✅ Test terminé!\n")


def main():
    """Menu principal"""
    print("""
╔══════════════════════════════════════════════════════════╗
║          🧪  TEST D'ENVOI D'INPUTS - PS5                ║
║                                                          ║
║  Utilisez ce script pour tester vos inputs virtuels     ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    while True:
        print("\n" + "="*60)
        print("TESTS DISPONIBLES")
        print("="*60)
        print("\n1. 🎮 Test boutons simples (CROSS, CIRCLE, etc.)")
        print("2. 🕹️  Test joysticks")
        print("3. 🎯 Test gâchettes (L2/R2)")
        print("4. 🎪 Test combo (Konami Code)")
        print("5. ⚡ Test personnalisé (modifiez le code!)")
        print("6. 🚀 Lancer TOUS les tests")
        print("7. ❌ Quitter")
        print()
        
        try:
            choice = input("Votre choix: ").strip()
            
            if choice == "1":
                test_boutons_simples()
            elif choice == "2":
                test_joysticks()
            elif choice == "3":
                test_triggers()
            elif choice == "4":
                test_combo()
            elif choice == "5":
                test_macro_personnalise()
            elif choice == "6":
                test_boutons_simples()
                test_joysticks()
                test_triggers()
                test_combo()
                test_macro_personnalise()
                print("\n🎉 Tous les tests sont terminés!")
            elif choice == "7":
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
