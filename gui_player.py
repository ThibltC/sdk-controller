#!/usr/bin/env python3
"""
Interface graphique pour le Script Player
Application Windows pour exécuter des macros sur PS Remote Play
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import os
import glob
from script_player import MacroScript


class MacroPlayerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 PS5 Macro Player")
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        
        self.current_script = None
        self.execution_thread = None
        self.is_running = False
        
        self.setup_ui()
        self.refresh_scripts()
    
    def setup_ui(self):
        """Crée l'interface"""
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Header
        header_frame = tk.Frame(self.root, bg="#1e3a5f", height=80)
        header_frame.pack(fill=tk.X, side=tk.TOP)
        header_frame.pack_propagate(False)
        
        title = tk.Label(
            header_frame,
            text="🎮 PS5 Macro Player",
            font=("Arial", 24, "bold"),
            bg="#1e3a5f",
            fg="white"
        )
        title.pack(pady=20)
        
        # Main container
        main_frame = tk.Frame(self.root, padx=20, pady=20)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left panel - Liste des scripts
        left_panel = tk.Frame(main_frame)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        scripts_label = tk.Label(
            left_panel,
            text="📂 Scripts disponibles",
            font=("Arial", 14, "bold")
        )
        scripts_label.pack(anchor=tk.W, pady=(0, 10))
        
        # Listbox avec scrollbar
        list_frame = tk.Frame(left_panel)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.scripts_listbox = tk.Listbox(
            list_frame,
            font=("Courier", 11),
            yscrollcommand=scrollbar.set,
            selectmode=tk.SINGLE,
            bg="#f5f5f5",
            relief=tk.FLAT,
            highlightthickness=1,
            highlightcolor="#1e3a5f"
        )
        self.scripts_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.scripts_listbox.yview)
        
        self.scripts_listbox.bind('<<ListboxSelect>>', self.on_script_select)
        
        # Bouton refresh
        refresh_btn = tk.Button(
            left_panel,
            text="🔄 Actualiser",
            command=self.refresh_scripts,
            bg="#e0e0e0",
            relief=tk.FLAT,
            font=("Arial", 10),
            cursor="hand2"
        )
        refresh_btn.pack(pady=(10, 0), fill=tk.X)
        
        # Right panel - Contrôles et log
        right_panel = tk.Frame(main_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Info du script sélectionné
        info_frame = tk.LabelFrame(
            right_panel,
            text="ℹ️ Script sélectionné",
            font=("Arial", 12, "bold"),
            padx=10,
            pady=10
        )
        info_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.script_name_label = tk.Label(
            info_frame,
            text="Aucun script sélectionné",
            font=("Arial", 11),
            fg="#666"
        )
        self.script_name_label.pack(anchor=tk.W)
        
        self.script_info_label = tk.Label(
            info_frame,
            text="",
            font=("Arial", 9),
            fg="#999"
        )
        self.script_info_label.pack(anchor=tk.W)
        
        # Backend selection
        backend_frame = tk.LabelFrame(
            right_panel,
            text="🔧 Backend",
            font=("Arial", 11, "bold"),
            padx=10,
            pady=10
        )
        backend_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.backend_var = tk.StringVar(value="auto")
        backends = [
            ("Auto (recommandé)", "auto"),
            ("vJoy (Windows)", "vjoy"),
            ("PyAutoGUI (Clavier)", "pyautogui"),
            ("Visuel (Test)", "visual")
        ]
        
        for text, value in backends:
            rb = tk.Radiobutton(
                backend_frame,
                text=text,
                variable=self.backend_var,
                value=value,
                font=("Arial", 10)
            )
            rb.pack(anchor=tk.W)
        
        # Boutons de contrôle
        control_frame = tk.Frame(right_panel)
        control_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.play_btn = tk.Button(
            control_frame,
            text="▶️ Lancer",
            command=self.play_script,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            height=2
        )
        self.play_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.stop_btn = tk.Button(
            control_frame,
            text="⏹️ Arrêter",
            command=self.stop_script,
            bg="#f44336",
            fg="white",
            font=("Arial", 12, "bold"),
            relief=tk.FLAT,
            cursor="hand2",
            height=2,
            state=tk.DISABLED
        )
        self.stop_btn.pack(side=tk.RIGHT, fill=tk.X, expand=True, padx=(5, 0))
        
        # Log
        log_frame = tk.LabelFrame(
            right_panel,
            text="📜 Journal d'exécution",
            font=("Arial", 11, "bold"),
            padx=10,
            pady=10
        )
        log_frame.pack(fill=tk.BOTH, expand=True)
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            font=("Courier", 9),
            bg="#2b2b2b",
            fg="#00ff00",
            relief=tk.FLAT,
            wrap=tk.WORD
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        clear_log_btn = tk.Button(
            log_frame,
            text="🗑️ Effacer",
            command=self.clear_log,
            bg="#e0e0e0",
            relief=tk.FLAT,
            font=("Arial", 9),
            cursor="hand2"
        )
        clear_log_btn.pack(pady=(5, 0), fill=tk.X)
        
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
    
    def log(self, message):
        """Ajoute un message au log"""
        self.log_text.insert(tk.END, message + "\n")
        self.log_text.see(tk.END)
        self.root.update()
    
    def clear_log(self):
        """Efface le log"""
        self.log_text.delete(1.0, tk.END)
    
    def refresh_scripts(self):
        """Recharge la liste des scripts"""
        self.scripts_listbox.delete(0, tk.END)
        
        macros_dir = "macros"
        if not os.path.exists(macros_dir):
            os.makedirs(macros_dir)
            self.log("⚠️ Dossier 'macros' créé. Ajoutez vos scripts .txt dedans.")
            return
        
        script_files = glob.glob(os.path.join(macros_dir, "*.txt"))
        
        if not script_files:
            self.scripts_listbox.insert(tk.END, "Aucun script trouvé")
            self.log("⚠️ Aucun script .txt trouvé dans le dossier 'macros'")
            return
        
        for filepath in sorted(script_files):
            filename = os.path.basename(filepath)
            self.scripts_listbox.insert(tk.END, filename)
        
        self.log(f"✅ {len(script_files)} script(s) chargé(s)")
        self.update_status(f"{len(script_files)} script(s) disponible(s)")
    
    def on_script_select(self, event):
        """Gère la sélection d'un script"""
        selection = self.scripts_listbox.curselection()
        if not selection:
            return
        
        filename = self.scripts_listbox.get(selection[0])
        if filename == "Aucun script trouvé":
            return
        
        filepath = os.path.join("macros", filename)
        
        # Compte les commandes
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                lines = [l.strip() for l in f.readlines() 
                        if l.strip() and not l.strip().startswith('#')]
            
            self.script_name_label.config(text=filename, fg="#000")
            self.script_info_label.config(text=f"{len(lines)} commande(s)")
            self.current_script = filepath
            self.log(f"📄 Script sélectionné: {filename}")
            
        except Exception as e:
            self.log(f"❌ Erreur de lecture: {e}")
    
    def play_script(self):
        """Lance l'exécution du script"""
        if not self.current_script:
            messagebox.showwarning("Attention", "Veuillez sélectionner un script")
            return
        
        if self.is_running:
            messagebox.showinfo("Info", "Un script est déjà en cours d'exécution")
            return
        
        self.is_running = True
        self.play_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.update_status("▶️ Exécution en cours...")
        
        # Lance dans un thread
        self.execution_thread = threading.Thread(target=self._execute_script, daemon=True)
        self.execution_thread.start()
    
    def _execute_script(self):
        """Exécute le script (dans un thread)"""
        try:
            backend = self.backend_var.get()
            self.log(f"\n{'='*50}")
            self.log(f"▶️ DÉMARRAGE: {os.path.basename(self.current_script)}")
            self.log(f"Backend: {backend}")
            self.log(f"{'='*50}\n")
            
            # Parse le script
            script = MacroScript(self.current_script, backend=backend)
            
            # Redirige la sortie vers le log
            import sys
            from io import StringIO
            
            old_stdout = sys.stdout
            sys.stdout = StringIO()
            
            try:
                script.parse()
                script.execute(dry_run=False, verbose=True)
            finally:
                output = sys.stdout.getvalue()
                sys.stdout = old_stdout
                
                # Affiche dans le log
                for line in output.split('\n'):
                    if line.strip():
                        self.log(line)
            
            self.log(f"\n{'='*50}")
            self.log("✅ Script terminé avec succès")
            self.log(f"{'='*50}\n")
            
        except Exception as e:
            self.log(f"\n❌ ERREUR: {e}")
            messagebox.showerror("Erreur", f"Erreur lors de l'exécution:\n{e}")
        
        finally:
            self.is_running = False
            self.root.after(0, self._reset_buttons)
    
    def stop_script(self):
        """Arrête l'exécution (pas encore implémenté proprement)"""
        if self.execution_thread and self.execution_thread.is_alive():
            self.log("\n⚠️ Arrêt demandé (appuyez sur Ctrl+C dans le terminal si nécessaire)")
            messagebox.showinfo(
                "Arrêt",
                "Pour arrêter complètement, fermez l'application.\n"
                "Une meilleure gestion d'arrêt sera ajoutée dans une future version."
            )
    
    def _reset_buttons(self):
        """Réinitialise l'état des boutons"""
        self.play_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.update_status("Prêt")
    
    def update_status(self, message):
        """Met à jour la barre de status"""
        self.status_bar.config(text=message)


def main():
    """Lance l'application"""
    root = tk.Tk()
    app = MacroPlayerGUI(root)
    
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
