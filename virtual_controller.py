#!/usr/bin/env python3
"""
Virtual Controller - Backend d'injection d'inputs pour manette PS5
Simule une manette virtuelle qui envoie des inputs au système
"""

import time
from abc import ABC, abstractmethod
from typing import Dict, Optional


class VirtualControllerBackend(ABC):
    """Interface abstraite pour les backends d'injection"""
    
    @abstractmethod
    def press_button(self, button: str):
        """Appuie sur un bouton"""
        pass
    
    @abstractmethod
    def release_button(self, button: str):
        """Relâche un bouton"""
        pass
    
    @abstractmethod
    def set_stick(self, stick: str, x: float, y: float):
        """Positionne un joystick"""
        pass
    
    @abstractmethod
    def set_trigger(self, trigger: str, value: float):
        """Positionne une gâchette"""
        pass
    
    @abstractmethod
    def reset(self):
        """Réinitialise tous les inputs"""
        pass
    
    @abstractmethod
    def close(self):
        """Ferme le backend"""
        pass


class VisualBackend(VirtualControllerBackend):
    """
    Backend visuel - Affiche les actions dans le terminal
    Utile pour tester les scripts sans injection réelle
    """
    
    def __init__(self):
        self.state = {
            'buttons': set(),
            'left_stick': (0.0, 0.0),
            'right_stick': (0.0, 0.0),
            'l2': 0.0,
            'r2': 0.0
        }
        print("🖥️  Backend Visuel activé (mode test)")
    
    def press_button(self, button: str):
        self.state['buttons'].add(button)
        print(f"  🔽 {button}")
    
    def release_button(self, button: str):
        self.state['buttons'].discard(button)
        print(f"  🔼 {button}")
    
    def set_stick(self, stick: str, x: float, y: float):
        self.state[f'{stick}_stick'] = (x, y)
        print(f"  🕹️  {stick}: ({x:+.2f}, {y:+.2f})")
    
    def set_trigger(self, trigger: str, value: float):
        self.state[trigger] = value
        print(f"  🎮 {trigger.upper()}: {value:.2f}")
    
    def reset(self):
        self.state['buttons'].clear()
        self.state['left_stick'] = (0.0, 0.0)
        self.state['right_stick'] = (0.0, 0.0)
        self.state['l2'] = 0.0
        self.state['r2'] = 0.0
    
    def close(self):
        print("🖥️  Backend Visuel fermé")


class PyAutoGUIBackend(VirtualControllerBackend):
    """
    Backend PyAutoGUI - Mappe les boutons sur le clavier
    Fonctionne si le jeu supporte le clavier
    """
    
    # Mapping par défaut (personnalisable)
    DEFAULT_MAPPING = {
        'CROSS': 'space',
        'CIRCLE': 'e',
        'SQUARE': 'q',
        'TRIANGLE': 'f',
        'L1': 'shift',
        'R1': 'ctrl',
        'L2': 'c',
        'R2': 'v',
        'L3': 'z',
        'R3': 'x',
        'DPAD_UP': 'up',
        'DPAD_DOWN': 'down',
        'DPAD_LEFT': 'left',
        'DPAD_RIGHT': 'right',
        'SHARE': 'tab',
        'OPTIONS': 'esc',
    }
    
    def __init__(self, mapping: Optional[Dict[str, str]] = None):
        try:
            import pyautogui
            self.pyautogui = pyautogui
            self.mapping = mapping or self.DEFAULT_MAPPING
            self.pressed_keys = set()
            print("⌨️  Backend PyAutoGUI activé")
            print("   Mapping: Boutons → Clavier")
        except ImportError:
            raise ImportError("PyAutoGUI non installé. Installez avec: pip install pyautogui")
    
    def press_button(self, button: str):
        if button in self.mapping:
            key = self.mapping[button]
            self.pyautogui.keyDown(key)
            self.pressed_keys.add(key)
            print(f"  ⌨️  {button} → {key} (pressé)")
    
    def release_button(self, button: str):
        if button in self.mapping:
            key = self.mapping[button]
            if key in self.pressed_keys:
                self.pyautogui.keyUp(key)
                self.pressed_keys.discard(key)
                print(f"  ⌨️  {button} → {key} (relâché)")
    
    def set_stick(self, stick: str, x: float, y: float):
        # Les joysticks sont difficiles à mapper sur clavier
        # On peut simuler avec les flèches ou WASD
        print(f"  🕹️  {stick}: ({x:+.2f}, {y:+.2f}) [non implémenté sur clavier]")
    
    def set_trigger(self, trigger: str, value: float):
        # Triggers mappées sur des touches
        button = 'L2' if trigger == 'l2' else 'R2'
        if value > 0.5:
            self.press_button(button)
        else:
            self.release_button(button)
    
    def reset(self):
        # Relâche toutes les touches
        for key in list(self.pressed_keys):
            self.pyautogui.keyUp(key)
        self.pressed_keys.clear()
    
    def close(self):
        self.reset()
        print("⌨️  Backend PyAutoGUI fermé")


class VJoyBackend(VirtualControllerBackend):
    """
    Backend vJoy - Manette virtuelle (Windows uniquement)
    """
    
    def __init__(self, device_id: int = 1):
        try:
            import pyvjoy
            self.vjoy = pyvjoy.VJoyDevice(device_id)
            print(f"🎮 Backend vJoy activé (Device #{device_id})")
        except ImportError:
            raise ImportError("pyvjoy non installé. Windows uniquement. pip install pyvjoy")
        except Exception as e:
            raise RuntimeError(f"Impossible d'initialiser vJoy: {e}")
        
        # Mapping des boutons vJoy
        self.button_mapping = {
            'CROSS': 1,
            'CIRCLE': 2,
            'SQUARE': 3,
            'TRIANGLE': 4,
            'L1': 5,
            'R1': 6,
            'L2': 7,
            'R2': 8,
            'SHARE': 9,
            'OPTIONS': 10,
            'L3': 11,
            'R3': 12,
        }
    
    def press_button(self, button: str):
        if button in self.button_mapping:
            btn_id = self.button_mapping[button]
            self.vjoy.set_button(btn_id, 1)
            print(f"  🎮 {button} pressé")
    
    def release_button(self, button: str):
        if button in self.button_mapping:
            btn_id = self.button_mapping[button]
            self.vjoy.set_button(btn_id, 0)
            print(f"  🎮 {button} relâché")
    
    def set_stick(self, stick: str, x: float, y: float):
        # Convertit -1..1 vers 0..32768
        x_val = int((x + 1.0) * 16384)
        y_val = int((y + 1.0) * 16384)
        
        if stick == 'left':
            self.vjoy.set_axis(pyvjoy.HID_USAGE_X, x_val)
            self.vjoy.set_axis(pyvjoy.HID_USAGE_Y, y_val)
        elif stick == 'right':
            self.vjoy.set_axis(pyvjoy.HID_USAGE_RX, x_val)
            self.vjoy.set_axis(pyvjoy.HID_USAGE_RY, y_val)
    
    def set_trigger(self, trigger: str, value: float):
        # Convertit 0..1 vers 0..32768
        trigger_val = int(value * 32768)
        
        if trigger == 'l2':
            self.vjoy.set_axis(pyvjoy.HID_USAGE_Z, trigger_val)
        elif trigger == 'r2':
            self.vjoy.set_axis(pyvjoy.HID_USAGE_RZ, trigger_val)
    
    def reset(self):
        self.vjoy.reset()
    
    def close(self):
        self.reset()
        print("🎮 Backend vJoy fermé")


class VirtualController:
    """
    Contrôleur virtuel unifié
    Choisit automatiquement le meilleur backend disponible
    """
    
    def __init__(self, backend: str = 'auto'):
        """
        Initialise le contrôleur virtuel
        
        Args:
            backend: 'auto', 'visual', 'pyautogui', 'vjoy'
        """
        self.backend = None
        
        if backend == 'auto':
            # Essaie les backends dans l'ordre
            try:
                self.backend = VJoyBackend()
                print("✅ Backend vJoy sélectionné")
            except:
                try:
                    self.backend = PyAutoGUIBackend()
                    print("✅ Backend PyAutoGUI sélectionné")
                except:
                    self.backend = VisualBackend()
                    print("✅ Backend Visuel sélectionné (mode test)")
        
        elif backend == 'visual':
            self.backend = VisualBackend()
        
        elif backend == 'pyautogui':
            self.backend = PyAutoGUIBackend()
        
        elif backend == 'vjoy':
            self.backend = VJoyBackend()
        
        else:
            raise ValueError(f"Backend inconnu: {backend}")
    
    def press(self, button: str):
        """Appuie sur un bouton"""
        self.backend.press_button(button)
    
    def release(self, button: str):
        """Relâche un bouton"""
        self.backend.release_button(button)
    
    def tap(self, button: str, duration: float = 0.1):
        """Appuie et relâche un bouton"""
        self.press(button)
        time.sleep(duration)
        self.release(button)
    
    def set_stick(self, stick: str, x: float, y: float):
        """Positionne un joystick"""
        self.backend.set_stick(stick, x, y)
    
    def set_trigger(self, trigger: str, value: float):
        """Positionne une gâchette"""
        self.backend.set_trigger(trigger, value)
    
    def reset(self):
        """Réinitialise tous les inputs"""
        self.backend.reset()
    
    def close(self):
        """Ferme le contrôleur"""
        self.backend.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


# Test du module
if __name__ == "__main__":
    print("🧪 Test du Virtual Controller\n")
    
    with VirtualController(backend='visual') as controller:
        print("\n1. Test des boutons:")
        controller.tap('CROSS')
        time.sleep(0.5)
        controller.tap('CIRCLE')
        
        print("\n2. Test des joysticks:")
        controller.set_stick('left', 1.0, 0.0)
        time.sleep(0.5)
        controller.set_stick('left', 0.0, 0.0)
        
        print("\n3. Test des triggers:")
        controller.set_trigger('r2', 1.0)
        time.sleep(0.5)
        controller.set_trigger('r2', 0.0)
        
        print("\n4. Reset")
        controller.reset()
    
    print("\n✅ Test terminé!")
