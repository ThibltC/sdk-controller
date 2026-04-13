#!/usr/bin/env python3
"""
Interface Graphique Unifiée - PS5 Controller SDK
Interface complète pour tester, enregistrer et rejouer des macros
"""

import os

# Avant tkinter : évite l'avertissement de dépréciation du Tk système sur macOS
os.environ.setdefault("TK_SILENCE_DEPRECATION", "1")

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import json
import time
import glob
from datetime import datetime

# Import conditionnel de pygame
try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False
    print("⚠️ pygame non disponible - Les fonctionnalités de manette seront limitées")

# Import conditionnel du SDK
try:
    from ps5_controller import PS5ControllerSimple, PS5Button
    SDK_AVAILABLE = True
except ImportError:
    SDK_AVAILABLE = False
    print("⚠️ SDK PS5 Controller non disponible")


class PS5ControllerInterface:
    """Interface graphique principale pour le SDK PS5 Controller"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 PS5 Controller SDK - Interface")
        self.root.geometry("900x700")
        self.root.resizable(True, True)
        
        # État de l'application
        self.controller = None
        self.recording = False
        self.recording_data = []
        self.recording_start_time = None
        self.playing = False
        self.monitor_thread = None
        self.monitor_running = False
        
        # Dossier macros
        self.macros_dir = "macros"
        if not os.path.exists(self.macros_dir):
            os.makedirs(self.macros_dir)
        
        self.setup_ui()
        
    def setup_ui(self):
        """Crée l'interface utilisateur"""
        # Header
        header_frame = tk.Frame(self.root, bg="#1e3a5f", height=70)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        header_frame.pack_propagate(False)
        
        title = tk.Label(
            header_frame,
            text="🎮 PS5 Controller SDK",
            font=("Arial", 22, "bold"),
            bg="#1e3a5f",
            fg="white"
        )
        title.pack(pady=15)
        
        # Notebook (onglets)
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Onglet 1: Test des inputs
        self.tab_test = tk.Frame(notebook)
        notebook.add(self.tab_test, text="🕹️  Test des Inputs")
        self.setup_test_tab()
        
        # Onglet 2: Enregistrement
        self.tab_record = tk.Frame(notebook)
        notebook.add(self.tab_record, text="🔴 Enregistrer")
        self.setup_record_tab()
        
        # Onglet 3: Lecture
        self.tab_play = tk.Frame(notebook)
        notebook.add(self.tab_play, text="▶️  Lire Macros")
        self.setup_play_tab()
        
        # Status bar
        self.status_bar = tk.Label(
            self.root,
            text="Prêt",
            bd=1,
            relief=tk.SUNKEN,
            anchor=tk.W,
            bg="#f0f0f0",
            font=("Arial", 9)
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    # ============================================
    # ONGLET 1: TEST DES INPUTS
    # ============================================
    
    def setup_test_tab(self):
        """Configure l'onglet de test des inputs"""
        main_frame = tk.Frame(self.tab_test, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Instructions
        info_label = tk.Label(
            main_frame,
            text="Testez votre manette en temps réel - Tous les inputs seront affichés ci-dessous",
            font=("Arial", 11),
            fg="#666"
        )
        info_label.pack(pady=(0, 15))
        
        # Boutons de contrôle
        control_frame = tk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.start_monitor_btn = tk.Button(
            control_frame,
            text="▶️ Démarrer le Monitoring",
            command=self.start_monitoring,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 11, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            height=2
        )
        self.start_monitor_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.stop_monitor_btn = tk.Button(
            control_frame,
            text="⏹️ Arrêter",
            command=self.stop_monitoring,
            bg="#f44336",
            fg="white",
            font=("Arial", 11, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            height=2,
            state=tk.DISABLED
        )
        self.stop_monitor_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(5, 0))
        
        # Zone d'affichage des inputs
        display_frame = tk.LabelFrame(
            main_frame,
            text="📊 Inputs en temps réel",
            font=("Arial", 11, "bold"),
            padx=10,
            pady=10
        )
        display_frame.pack(fill=tk.BOTH, expand=True)
        
        self.test_display = scrolledtext.ScrolledText(
            display_frame,
            font=("Courier", 10),
            bg="#2b2b2b",
            fg="#00ff00",
            relief=tk.FLAT,
            wrap=tk.WORD,
            height=20
        )
        self.test_display.pack(fill=tk.BOTH, expand=True)
        
        clear_btn = tk.Button(
            display_frame,
            text="🗑️ Effacer",
            command=lambda: self.test_display.delete(1.0, tk.END),
            bg="#e0e0e0",
            relief=tk.FLAT,
            font=("Arial", 9),
            cursor="hand2"
        )
        clear_btn.pack(pady=(5, 0), fill=tk.X)
    
    def start_monitoring(self):
        """Démarre le monitoring des inputs"""
        if self.monitor_running:
            return
        
        self.monitor_running = True
        self.start_monitor_btn.config(state=tk.DISABLED)
        self.stop_monitor_btn.config(state=tk.NORMAL)
        self.update_status("🔍 Monitoring en cours...")
        
        # Lance le thread de monitoring
        self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        self.monitor_thread.start()
    
    def stop_monitoring(self):
        """Arrête le monitoring"""
        self.monitor_running = False
        self.start_monitor_btn.config(state=tk.NORMAL)
        self.stop_monitor_btn.config(state=tk.DISABLED)
        self.update_status("Prêt")
        self.log_test("⏹️ Monitoring arrêté\n")
    
    def _monitor_loop(self):
        """Boucle de monitoring des inputs (thread)"""
        if not SDK_AVAILABLE:
            self.log_test("❌ SDK PS5 Controller non disponible!\n")
            self.log_test("Installez pygame: venv/bin/pip install pygame\n")
            self.root.after(0, self.stop_monitoring)
            return
        
        try:
            controller = PS5ControllerSimple(deadzone=0.15)
            
            if not controller.joystick:
                self.log_test("❌ Aucune manette détectée!\n")
                self.root.after(0, self.stop_monitoring)
                return
            
            self.log_test("✅ Manette détectée! Monitoring démarré...\n\n")
            
            last_state = None
            
            while self.monitor_running:
                state = controller.update()
                
                # Affiche les changements de boutons
                for button in PS5Button:
                    if state.buttons[button]:
                        if last_state is None or not last_state.buttons[button]:
                            self.log_test(f"🎮 [{button.name}] PRESSÉ\n")
                
                # Affiche les joysticks s'ils bougent
                js = state.joysticks
                if abs(js.left_x) > 0.1 or abs(js.left_y) > 0.1:
                    self.log_test(f"🕹️ Joystick Gauche: X={js.left_x:+.2f} Y={js.left_y:+.2f}\n")
                
                if abs(js.right_x) > 0.1 or abs(js.right_y) > 0.1:
                    self.log_test(f"🕹️ Joystick Droit: X={js.right_x:+.2f} Y={js.right_y:+.2f}\n")
                
                # Affiche les triggers
                tr = state.triggers
                if tr.l2 > 0.1:
                    self.log_test(f"🎯 L2: {tr.l2:.2f}\n")
                if tr.r2 > 0.1:
                    self.log_test(f"🎯 R2: {tr.r2:.2f}\n")
                
                last_state = state
                time.sleep(0.05)
            
            controller.close()
            
        except Exception as e:
            self.log_test(f"❌ Erreur: {e}\n")
            self.root.after(0, self.stop_monitoring)
    
    def log_test(self, message):
        """Affiche un message dans le test display"""
        self.test_display.insert(tk.END, message)
        self.test_display.see(tk.END)
    
    # ============================================
    # ONGLET 2: ENREGISTREMENT
    # ============================================
    
    def setup_record_tab(self):
        """Configure l'onglet d'enregistrement"""
        main_frame = tk.Frame(self.tab_record, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Instructions
        instructions = tk.Label(
            main_frame,
            text="Enregistrez une nouvelle macro avec votre manette\n"
                 "Appuyez sur TRIANGLE pour démarrer, CIRCLE pour arrêter",
            font=("Arial", 11),
            fg="#666",
            justify=tk.LEFT
        )
        instructions.pack(pady=(0, 15))
        
        # Nom de la macro
        name_frame = tk.Frame(main_frame)
        name_frame.pack(fill=tk.X, pady=(0, 15))
        
        tk.Label(name_frame, text="Nom de la macro:", font=("Arial", 10)).pack(side=tk.LEFT)
        self.macro_name_entry = tk.Entry(name_frame, font=("Arial", 10), width=30)
        self.macro_name_entry.pack(side=tk.LEFT, padx=10)
        self.macro_name_entry.insert(0, f"macro_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
        
        # Boutons de contrôle
        control_frame = tk.Frame(main_frame)
        control_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.start_record_btn = tk.Button(
            control_frame,
            text="🔴 Commencer l'Enregistrement",
            command=self.start_recording,
            bg="#f44336",
            fg="white",
            font=("Arial", 11, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            height=2
        )
        self.start_record_btn.pack(fill=tk.X)
        
        # Statistiques
        stats_frame = tk.LabelFrame(
            main_frame,
            text="📊 Statistiques",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=15
        )
        stats_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.record_status_label = tk.Label(
            stats_frame,
            text="En attente...",
            font=("Arial", 12),
            fg="#666"
        )
        self.record_status_label.pack()
        
        self.record_time_label = tk.Label(
            stats_frame,
            text="Durée: 0.0s",
            font=("Arial", 10),
            fg="#999"
        )
        self.record_time_label.pack()
        
        self.record_frames_label = tk.Label(
            stats_frame,
            text="Frames: 0",
            font=("Arial", 10),
            fg="#999"
        )
        self.record_frames_label.pack()
        
        # Log
        log_frame = tk.LabelFrame(
            main_frame,
            text="📜 Journal",
            font=("Arial", 11, "bold"),
            padx=10,
            pady=10
        )
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        self.record_log = scrolledtext.ScrolledText(
            log_frame,
            font=("Courier", 9),
            bg="#2b2b2b",
            fg="#00ff00",
            relief=tk.FLAT,
            wrap=tk.WORD,
            height=10
        )
        self.record_log.pack(fill=tk.BOTH, expand=True)
    
    def start_recording(self):
        """Démarre l'enregistrement d'une macro"""
        if self.recording:
            return
        
        name = self.macro_name_entry.get().strip()
        if not name:
            messagebox.showwarning("Attention", "Veuillez entrer un nom pour la macro")
            return
        
        self.recording = True
        self.recording_data = []
        self.start_record_btn.config(state=tk.DISABLED)
        self.update_status("🔴 Enregistrement en cours...")
        
        # Lance l'enregistrement dans un thread
        thread = threading.Thread(target=self._record_macro, args=(name,), daemon=True)
        thread.start()
    
    def _record_macro(self, name):
        """Enregistre une macro (thread)"""
        if not SDK_AVAILABLE:
            self.log_record("❌ SDK PS5 Controller non disponible!\n")
            self.log_record("Installez pygame: venv/bin/pip install pygame\n")
            self.root.after(0, self._stop_recording_ui)
            return
        
        try:
            controller = PS5ControllerSimple(deadzone=0.15)
            
            if not controller.joystick:
                self.log_record("❌ Aucune manette détectée!\n")
                self.root.after(0, self._stop_recording_ui)
                return
            
            self.log_record(f"📝 Enregistrement: {name}\n")
            self.log_record("⏳ Appuyez sur TRIANGLE pour commencer...\n")
            self.root.after(0, lambda: self.record_status_label.config(
                text="Appuyez sur TRIANGLE pour commencer", fg="#ff9800"
            ))
            
            # Attend TRIANGLE
            while self.recording:
                state = controller.update()
                if state.buttons[PS5Button.TRIANGLE]:
                    break
                if state.buttons[PS5Button.PS]:
                    self.log_record("❌ Annulé\n")
                    controller.close()
                    self.root.after(0, self._stop_recording_ui)
                    return
                time.sleep(0.016)
            
            time.sleep(0.3)
            
            if not self.recording:
                controller.close()
                return
            
            # Enregistrement
            self.log_record("\n🔴 ENREGISTREMENT EN COURS...\n")
            self.log_record("(Appuyez sur CIRCLE pour arrêter)\n\n")
            self.root.after(0, lambda: self.record_status_label.config(
                text="🔴 ENREGISTREMENT", fg="#f44336"
            ))
            
            start_time = time.time()
            last_circle = False
            
            while self.recording:
                state = controller.update()
                current_time = time.time() - start_time
                
                # Arrête avec CIRCLE
                if state.buttons[PS5Button.CIRCLE] and not last_circle:
                    break
                last_circle = state.buttons[PS5Button.CIRCLE]
                
                # Enregistre la frame
                frame = {
                    'time': current_time,
                    'buttons': {},
                    'joysticks': {},
                    'triggers': {}
                }
                
                # Boutons (sauf CIRCLE et TRIANGLE)
                for button in PS5Button:
                    if button not in [PS5Button.CIRCLE, PS5Button.TRIANGLE, PS5Button.PS]:
                        if state.buttons[button]:
                            frame['buttons'][button.name] = True
                
                # Joysticks
                js = state.joysticks
                if abs(js.left_x) > 0.05 or abs(js.left_y) > 0.05:
                    frame['joysticks']['left'] = {'x': round(js.left_x, 3), 'y': round(js.left_y, 3)}
                if abs(js.right_x) > 0.05 or abs(js.right_y) > 0.05:
                    frame['joysticks']['right'] = {'x': round(js.right_x, 3), 'y': round(js.right_y, 3)}
                
                # Triggers
                tr = state.triggers
                if tr.l2 > 0.05:
                    frame['triggers']['l2'] = round(tr.l2, 3)
                if tr.r2 > 0.05:
                    frame['triggers']['r2'] = round(tr.r2, 3)
                
                # Ajoute la frame si elle contient des inputs
                if frame['buttons'] or frame['joysticks'] or frame['triggers']:
                    self.recording_data.append(frame)
                
                # Met à jour les stats
                self.root.after(0, lambda: self.record_time_label.config(
                    text=f"Durée: {current_time:.1f}s"
                ))
                self.root.after(0, lambda: self.record_frames_label.config(
                    text=f"Frames: {len(self.recording_data)}"
                ))
                
                time.sleep(0.016)
            
            controller.close()
            
            # Sauvegarde
            if self.recording_data:
                duration = self.recording_data[-1]['time']
                
                macro_data = {
                    'name': name,
                    'version': '1.0',
                    'date': datetime.now().isoformat(),
                    'duration': duration,
                    'frames': self.recording_data
                }
                
                filename = os.path.join(self.macros_dir, f"{name}.json")
                with open(filename, 'w') as f:
                    json.dump(macro_data, f, indent=2)
                
                self.log_record(f"\n⏹️ Enregistrement terminé!\n")
                self.log_record(f"   Durée: {duration:.2f}s\n")
                self.log_record(f"   Frames: {len(self.recording_data)}\n")
                self.log_record(f"💾 Macro sauvegardée: {filename}\n")
                
                self.root.after(0, lambda: self.record_status_label.config(
                    text=f"✅ Macro enregistrée: {name}", fg="#4CAF50"
                ))
            else:
                self.log_record("⚠️ Aucune frame enregistrée!\n")
            
        except Exception as e:
            self.log_record(f"❌ Erreur: {e}\n")
        finally:
            self.root.after(0, self._stop_recording_ui)
    
    def _stop_recording_ui(self):
        """Arrête l'enregistrement (UI)"""
        self.recording = False
        self.start_record_btn.config(state=tk.NORMAL)
        self.update_status("Prêt")
        # Génère un nouveau nom par défaut
        self.macro_name_entry.delete(0, tk.END)
        self.macro_name_entry.insert(0, f"macro_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
    
    def log_record(self, message):
        """Affiche un message dans le log d'enregistrement"""
        self.record_log.insert(tk.END, message)
        self.record_log.see(tk.END)
    
    # ============================================
    # ONGLET 3: LECTURE
    # ============================================
    
    def setup_play_tab(self):
        """Configure l'onglet de lecture"""
        main_frame = tk.Frame(self.tab_play, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Panel gauche - Liste des macros
        left_panel = tk.Frame(main_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        tk.Label(
            left_panel,
            text="📂 Macros disponibles",
            font=("Arial", 12, "bold")
        ).pack(anchor=tk.W, pady=(0, 10))
        
        # Listbox
        list_frame = tk.Frame(left_panel)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.macros_listbox = tk.Listbox(
            list_frame,
            font=("Courier", 10),
            yscrollcommand=scrollbar.set,
            selectmode=tk.SINGLE,
            bg="#f5f5f5",
            relief=tk.FLAT
        )
        self.macros_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.macros_listbox.yview)
        
        self.macros_listbox.bind('<<ListboxSelect>>', self.on_macro_select)
        
        # Boutons
        btn_frame = tk.Frame(left_panel)
        btn_frame.pack(pady=(10, 0), fill=tk.X)
        
        tk.Button(
            btn_frame,
            text="🔄 Actualiser",
            command=self.refresh_macros,
            bg="#e0e0e0",
            relief=tk.FLAT,
            cursor="hand2"
        ).pack(fill=tk.X)
        
        # Panel droit - Contrôles
        right_panel = tk.Frame(main_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Info macro
        info_frame = tk.LabelFrame(
            right_panel,
            text="ℹ️ Macro sélectionnée",
            font=("Arial", 11, "bold"),
            padx=15,
            pady=15
        )
        info_frame.pack(fill=tk.X, pady=(0, 15))
        
        self.macro_info_label = tk.Label(
            info_frame,
            text="Aucune macro sélectionnée",
            font=("Arial", 10),
            fg="#666",
            justify=tk.LEFT
        )
        self.macro_info_label.pack(anchor=tk.W)
        
        # Boutons de lecture
        tk.Button(
            right_panel,
            text="▶️ Jouer (une fois)",
            command=self.play_macro_once,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 11, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            height=2
        ).pack(fill=tk.X, pady=(0, 10))
        
        tk.Button(
            right_panel,
            text="🔄 Jouer en Boucle",
            command=self.play_macro_loop,
            bg="#2196F3",
            fg="white",
            font=("Arial", 11, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            height=2
        ).pack(fill=tk.X)
        
        # Log
        log_frame = tk.LabelFrame(
            right_panel,
            text="📜 Journal",
            font=("Arial", 11, "bold"),
            padx=10,
            pady=10
        )
        log_frame.pack(fill=tk.BOTH, expand=True, pady=(15, 0))
        
        self.play_log = scrolledtext.ScrolledText(
            log_frame,
            font=("Courier", 9),
            bg="#2b2b2b",
            fg="#00ff00",
            relief=tk.FLAT,
            wrap=tk.WORD
        )
        self.play_log.pack(fill=tk.BOTH, expand=True)
        
        # Charge les macros
        self.refresh_macros()
    
    def refresh_macros(self):
        """Recharge la liste des macros"""
        self.macros_listbox.delete(0, tk.END)
        
        macro_files = glob.glob(os.path.join(self.macros_dir, "*.json"))
        
        if not macro_files:
            self.macros_listbox.insert(tk.END, "Aucune macro trouvée")
            return
        
        for filepath in sorted(macro_files):
            filename = os.path.basename(filepath)
            self.macros_listbox.insert(tk.END, filename)
    
    def on_macro_select(self, event):
        """Gère la sélection d'une macro"""
        selection = self.macros_listbox.curselection()
        if not selection:
            return
        
        filename = self.macros_listbox.get(selection[0])
        if filename == "Aucune macro trouvée":
            return
        
        filepath = os.path.join(self.macros_dir, filename)
        
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            
            name = data.get('name', filename)
            duration = data.get('duration', 0)
            frames = len(data.get('frames', []))
            date = data.get('date', 'N/A')
            
            if date != 'N/A':
                date = datetime.fromisoformat(date).strftime('%d/%m/%Y %H:%M')
            
            info_text = f"Nom: {name}\n"
            info_text += f"Durée: {duration:.2f}s\n"
            info_text += f"Frames: {frames}\n"
            info_text += f"Créée: {date}"
            
            self.macro_info_label.config(text=info_text)
            
        except Exception as e:
            self.log_play(f"❌ Erreur de lecture: {e}\n")
    
    def play_macro_once(self):
        """Joue la macro sélectionnée une fois"""
        self._play_macro(loop=False)
    
    def play_macro_loop(self):
        """Joue la macro en boucle"""
        self._play_macro(loop=True)
    
    def _play_macro(self, loop=False):
        """Joue une macro"""
        selection = self.macros_listbox.curselection()
        if not selection:
            messagebox.showwarning("Attention", "Veuillez sélectionner une macro")
            return
        
        filename = self.macros_listbox.get(selection[0])
        if filename == "Aucune macro trouvée":
            return
        
        filepath = os.path.join(self.macros_dir, filename)
        
        # Lance la lecture dans un thread
        thread = threading.Thread(target=self._play_macro_thread, args=(filepath, loop), daemon=True)
        thread.start()
    
    def _play_macro_thread(self, filepath, loop):
        """Thread de lecture de macro"""
        try:
            with open(filepath, 'r') as f:
                macro = json.load(f)
            
            name = macro['name']
            frames = macro['frames']
            duration = macro['duration']
            
            self.log_play(f"\n▶️ LECTURE: {name}\n")
            self.log_play(f"   Durée: {duration:.2f}s | Frames: {len(frames)}\n")
            if loop:
                self.log_play("   Mode: BOUCLE (fermez l'app pour arrêter)\n")
            self.log_play("\n")
            
            iteration = 0
            
            while True:
                iteration += 1
                if loop:
                    self.log_play(f"🔄 Itération {iteration}\n")
                
                start_time = time.time()
                
                for frame in frames:
                    # Attend le bon timing
                    target_time = start_time + frame['time']
                    while time.time() < target_time:
                        time.sleep(0.001)
                    
                    # Affiche les inputs
                    outputs = []
                    
                    if frame.get('buttons'):
                        btn_str = ', '.join(frame['buttons'].keys())
                        outputs.append(f"🎮 {btn_str}")
                    
                    if 'left' in frame.get('joysticks', {}):
                        js = frame['joysticks']['left']
                        outputs.append(f"🕹️L({js['x']:+.2f},{js['y']:+.2f})")
                    
                    if 'right' in frame.get('joysticks', {}):
                        js = frame['joysticks']['right']
                        outputs.append(f"🕹️R({js['x']:+.2f},{js['y']:+.2f})")
                    
                    if frame.get('triggers'):
                        tr = frame['triggers']
                        if 'l2' in tr:
                            outputs.append(f"L2:{tr['l2']:.2f}")
                        if 'r2' in tr:
                            outputs.append(f"R2:{tr['r2']:.2f}")
                    
                    if outputs:
                        elapsed = time.time() - start_time
                        self.log_play(f"[{elapsed:5.2f}s] " + " | ".join(outputs) + "\n")
                
                if not loop:
                    break
                
                time.sleep(0.5)
            
            self.log_play(f"\n✅ Terminé! ({iteration} lecture(s))\n")
            
        except Exception as e:
            self.log_play(f"❌ Erreur: {e}\n")
    
    def log_play(self, message):
        """Affiche un message dans le log de lecture"""
        self.play_log.insert(tk.END, message)
        self.play_log.see(tk.END)
    
    # ============================================
    # UTILITAIRES
    # ============================================
    
    def update_status(self, message):
        """Met à jour la barre de statut"""
        self.status_bar.config(text=message)


def main():
    """Lance l'interface"""
    root = tk.Tk()
    app = PS5ControllerInterface(root)
    
    # Centre la fenêtre
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()


if __name__ == "__main__":
    main()
