"""
SDK pour Manette PS5 (DualSense)
Ce module permet de lire et interpréter les inputs de votre manette PS5
Compatible avec PS Remote Play
"""

import pygame
import sys
from dataclasses import dataclass
from typing import Optional, Callable, Dict
from enum import Enum


class PS5Button(Enum):
    """Énumération des boutons de la manette PS5"""
    CROSS = 0  # X
    CIRCLE = 1  # O
    SQUARE = 2  # □
    TRIANGLE = 3  # △
    SHARE = 4
    PS = 5
    OPTIONS = 6
    L3 = 7  # Clic joystick gauche
    R3 = 8  # Clic joystick droit
    L1 = 9
    R1 = 10
    DPAD_UP = 11
    DPAD_DOWN = 12
    DPAD_LEFT = 13
    DPAD_RIGHT = 14
    TOUCHPAD = 15


@dataclass
class JoystickState:
    """État des joysticks"""
    left_x: float = 0.0  # -1.0 à 1.0
    left_y: float = 0.0
    right_x: float = 0.0
    right_y: float = 0.0


@dataclass
class TriggerState:
    """État des gâchettes"""
    l2: float = 0.0  # 0.0 à 1.0
    r2: float = 0.0


@dataclass
class ControllerState:
    """État complet de la manette"""
    buttons: Dict[PS5Button, bool]
    joysticks: JoystickState
    triggers: TriggerState
    connected: bool = True


class PS5Controller:
    """
    Classe principale pour gérer la manette PS5
    
    Exemple d'utilisation:
        controller = PS5Controller()
        
        @controller.on_button_press(PS5Button.CROSS)
        def on_cross(state):
            print("Bouton X pressé!")
        
        controller.run()
    """
    
    def __init__(self, deadzone: float = 0.1):
        """
        Initialise le contrôleur PS5
        
        Args:
            deadzone: Zone morte des joysticks (0.0 à 1.0)
        """
        pygame.init()
        pygame.joystick.init()
        
        self.deadzone = deadzone
        self.joystick: Optional[pygame.joystick.Joystick] = None
        self.running = False
        
        # Callbacks pour les événements
        self.button_press_callbacks: Dict[PS5Button, list] = {btn: [] for btn in PS5Button}
        self.button_release_callbacks: Dict[PS5Button, list] = {btn: [] for btn in PS5Button}
        self.axis_callbacks: list = []
        self.state_update_callbacks: list = []
        
        # État actuel
        self.current_state = ControllerState(
            buttons={btn: False for btn in PS5Button},
            joysticks=JoystickState(),
            triggers=TriggerState()
        )
        
        self._initialize_controller()
    
    def _initialize_controller(self):
        """Initialise la connexion avec la manette"""
        joystick_count = pygame.joystick.get_count()
        
        if joystick_count == 0:
            print("⚠️  Aucune manette détectée!")
            print("Connectez votre manette PS5 et relancez le programme.")
            self.current_state.connected = False
            return
        
        # Cherche la manette PS5
        for i in range(joystick_count):
            joystick = pygame.joystick.Joystick(i)
            joystick.init()
            name = joystick.get_name().lower()
            
            if "dualsense" in name or "ps5" in name or "wireless controller" in name:
                self.joystick = joystick
                print(f"✅ Manette PS5 connectée: {joystick.get_name()}")
                print(f"   Boutons: {joystick.get_numbuttons()}")
                print(f"   Axes: {joystick.get_numaxes()}")
                print(f"   Chapeaux: {joystick.get_numhats()}")
                self.current_state.connected = True
                return
        
        # Prend la première manette si aucune PS5 détectée
        self.joystick = pygame.joystick.Joystick(0)
        self.joystick.init()
        print(f"ℹ️  Manette détectée: {self.joystick.get_name()}")
        self.current_state.connected = True
    
    def _apply_deadzone(self, value: float) -> float:
        """Applique la zone morte aux valeurs des axes"""
        if abs(value) < self.deadzone:
            return 0.0
        return value
    
    def _update_state(self):
        """Met à jour l'état de la manette"""
        if not self.joystick:
            return
        
        # Joysticks
        try:
            left_x = self._apply_deadzone(self.joystick.get_axis(0))
            left_y = self._apply_deadzone(self.joystick.get_axis(1))
            right_x = self._apply_deadzone(self.joystick.get_axis(2))
            right_y = self._apply_deadzone(self.joystick.get_axis(3))
            
            self.current_state.joysticks = JoystickState(
                left_x=left_x,
                left_y=left_y,
                right_x=right_x,
                right_y=right_y
            )
        except:
            pass
        
        # Gâchettes (L2, R2)
        try:
            # Sur PS5, les triggers sont généralement les axes 4 et 5
            # Les valeurs vont de -1 à 1, on les normalise à 0-1
            l2_raw = self.joystick.get_axis(4)
            r2_raw = self.joystick.get_axis(5)
            
            l2 = (l2_raw + 1.0) / 2.0  # Normalise de -1..1 à 0..1
            r2 = (r2_raw + 1.0) / 2.0
            
            self.current_state.triggers = TriggerState(l2=l2, r2=r2)
        except:
            pass
        
        # Appelle les callbacks de mise à jour d'état
        for callback in self.state_update_callbacks:
            callback(self.current_state)
    
    def on_button_press(self, button: PS5Button):
        """Décorateur pour gérer les pressions de bouton"""
        def decorator(callback: Callable):
            self.button_press_callbacks[button].append(callback)
            return callback
        return decorator
    
    def on_button_release(self, button: PS5Button):
        """Décorateur pour gérer les relâchements de bouton"""
        def decorator(callback: Callable):
            self.button_release_callbacks[button].append(callback)
            return callback
        return decorator
    
    def on_axis_change(self, callback: Callable):
        """Enregistre un callback pour les changements d'axes"""
        self.axis_callbacks.append(callback)
        return callback
    
    def on_state_update(self, callback: Callable):
        """Enregistre un callback appelé à chaque mise à jour d'état"""
        self.state_update_callbacks.append(callback)
        return callback
    
    def get_state(self) -> ControllerState:
        """Retourne l'état actuel de la manette"""
        return self.current_state
    
    def is_connected(self) -> bool:
        """Vérifie si la manette est connectée"""
        return self.current_state.connected and self.joystick is not None
    
    def run(self, fps: int = 60):
        """
        Lance la boucle principale de lecture des inputs
        
        Args:
            fps: Nombre de mises à jour par seconde
        """
        if not self.is_connected():
            print("❌ Impossible de démarrer: aucune manette connectée")
            return
        
        self.running = True
        clock = pygame.time.Clock()
        
        print("\n🎮 SDK PS5 Controller démarré!")
        print("Appuyez sur OPTIONS + PS pour quitter\n")
        
        try:
            while self.running:
                # Gestion des événements
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False
                    
                    elif event.type == pygame.JOYBUTTONDOWN:
                        try:
                            button = PS5Button(event.button)
                            self.current_state.buttons[button] = True
                            
                            # Appelle les callbacks
                            for callback in self.button_press_callbacks[button]:
                                callback(self.current_state)
                        except ValueError:
                            pass
                    
                    elif event.type == pygame.JOYBUTTONUP:
                        try:
                            button = PS5Button(event.button)
                            self.current_state.buttons[button] = False
                            
                            # Appelle les callbacks
                            for callback in self.button_release_callbacks[button]:
                                callback(self.current_state)
                        except ValueError:
                            pass
                    
                    elif event.type == pygame.JOYAXISMOTION:
                        # Appelle les callbacks d'axes
                        for callback in self.axis_callbacks:
                            callback(event.axis, event.value)
                
                # Met à jour l'état
                self._update_state()
                
                # Vérifie la combinaison de sortie (OPTIONS + PS)
                if (self.current_state.buttons.get(PS5Button.OPTIONS, False) and 
                    self.current_state.buttons.get(PS5Button.PS, False)):
                    print("\n👋 Arrêt du SDK...")
                    self.running = False
                
                clock.tick(fps)
        
        except KeyboardInterrupt:
            print("\n⚠️  Interruption clavier détectée")
        
        finally:
            self.stop()
    
    def stop(self):
        """Arrête le contrôleur et nettoie les ressources"""
        self.running = False
        if self.joystick:
            self.joystick.quit()
        pygame.quit()
        print("✅ SDK PS5 Controller arrêté proprement")


class PS5ControllerSimple:
    """
    Version simplifiée pour une utilisation sans callbacks
    Idéal pour une boucle de jeu personnalisée
    """
    
    def __init__(self, deadzone: float = 0.1):
        pygame.init()
        pygame.joystick.init()
        
        self.deadzone = deadzone
        self.joystick: Optional[pygame.joystick.Joystick] = None
        
        if pygame.joystick.get_count() > 0:
            self.joystick = pygame.joystick.Joystick(0)
            self.joystick.init()
            print(f"✅ Manette connectée: {self.joystick.get_name()}")
    
    def update(self) -> ControllerState:
        """Met à jour et retourne l'état actuel"""
        pygame.event.pump()
        
        if not self.joystick:
            return ControllerState(
                buttons={btn: False for btn in PS5Button},
                joysticks=JoystickState(),
                triggers=TriggerState(),
                connected=False
            )
        
        # Lit les boutons
        buttons = {}
        for btn in PS5Button:
            try:
                buttons[btn] = self.joystick.get_button(btn.value)
            except:
                buttons[btn] = False
        
        # Lit les joysticks
        def apply_deadzone(val):
            return 0.0 if abs(val) < self.deadzone else val
        
        joysticks = JoystickState(
            left_x=apply_deadzone(self.joystick.get_axis(0)),
            left_y=apply_deadzone(self.joystick.get_axis(1)),
            right_x=apply_deadzone(self.joystick.get_axis(2)),
            right_y=apply_deadzone(self.joystick.get_axis(3))
        )
        
        # Lit les triggers
        try:
            l2 = (self.joystick.get_axis(4) + 1.0) / 2.0
            r2 = (self.joystick.get_axis(5) + 1.0) / 2.0
        except:
            l2, r2 = 0.0, 0.0
        
        triggers = TriggerState(l2=l2, r2=r2)
        
        return ControllerState(
            buttons=buttons,
            joysticks=joysticks,
            triggers=triggers,
            connected=True
        )
    
    def close(self):
        """Ferme la connexion"""
        if self.joystick:
            self.joystick.quit()
        pygame.quit()
