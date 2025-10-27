import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
from pynput import mouse, keyboard
from pynput.mouse import Button, Controller as MouseController
from pynput.keyboard import Key, Controller as KeyboardController, KeyCode

class AutoClicker:
    def __init__(self, root):
        self.root = root
        self.root.title("AutoClicker Pro")
        self.root.geometry("450x550")
        self.root.resizable(False, False)
        
        # Controladores
        self.mouse_controller = MouseController()
        self.keyboard_controller = KeyboardController()
        
        # Variables de estado
        self.running = False
        self.click_thread = None
        self.hotkey_listener = None
        
        # Variables de configuración
        self.click_type = tk.StringVar(value="left_click")
        self.click_mode = tk.StringVar(value="continuo")
        self.interval = tk.DoubleVar(value=1.0)
        self.hotkey = tk.StringVar(value="F6")
        self.selected_key = tk.StringVar(value="a")
        
        self.create_widgets()
        self.start_hotkey_listener()
        
    def create_widgets(self):
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Título
        title_label = ttk.Label(main_frame, text="⚡ AutoClicker Pro", 
                                font=("Arial", 18, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Sección 1: Tipo de Evento
        section1_frame = ttk.LabelFrame(main_frame, text="Tipo de Evento", padding="10")
        section1_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Radiobutton(section1_frame, text="Click Izquierdo", 
                        variable=self.click_type, value="left_click",
                        command=self.update_ui_state).grid(row=0, column=0, sticky=tk.W, pady=2)
        
        ttk.Radiobutton(section1_frame, text="Click Derecho", 
                        variable=self.click_type, value="right_click",
                        command=self.update_ui_state).grid(row=1, column=0, sticky=tk.W, pady=2)
        
        ttk.Radiobutton(section1_frame, text="Tecla del Teclado", 
                        variable=self.click_type, value="keyboard",
                        command=self.update_ui_state).grid(row=2, column=0, sticky=tk.W, pady=2)
        
        # Frame para selección de tecla
        self.key_frame = ttk.Frame(section1_frame)
        self.key_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(self.key_frame, text="Tecla:").grid(row=0, column=0, padx=(20, 5))
        self.key_entry = ttk.Entry(self.key_frame, textvariable=self.selected_key, width=10)
        self.key_entry.grid(row=0, column=1, padx=5)
        self.key_entry.config(state='disabled')
        
        # Sección 2: Modo de Click
        section2_frame = ttk.LabelFrame(main_frame, text="Modo de Acción", padding="10")
        section2_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Radiobutton(section2_frame, text="Click Continuo (con intervalo)", 
                        variable=self.click_mode, value="continuo",
                        command=self.update_ui_state).grid(row=0, column=0, sticky=tk.W, pady=2)
        
        ttk.Radiobutton(section2_frame, text="Mantener Presionado", 
                        variable=self.click_mode, value="mantener",
                        command=self.update_ui_state).grid(row=1, column=0, sticky=tk.W, pady=2)
        
        # Sección 3: Intervalo de Tiempo
        self.interval_frame = ttk.LabelFrame(main_frame, text="Intervalo entre Clicks", padding="10")
        self.interval_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        interval_inner_frame = ttk.Frame(self.interval_frame)
        interval_inner_frame.grid(row=0, column=0, columnspan=2)
        
        ttk.Label(interval_inner_frame, text="Segundos:").grid(row=0, column=0, padx=5)
        
        self.interval_spinbox = ttk.Spinbox(interval_inner_frame, from_=0.01, to=60.0, 
                                            textvariable=self.interval, width=10,
                                            increment=0.1, format="%.2f")
        self.interval_spinbox.grid(row=0, column=1, padx=5)
        
        # Atajos rápidos de intervalo
        ttk.Label(self.interval_frame, text="Atajos:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        
        quick_frame = ttk.Frame(self.interval_frame)
        quick_frame.grid(row=2, column=0, columnspan=2, pady=5)
        
        ttk.Button(quick_frame, text="0.01s", width=6,
                   command=lambda: self.interval.set(0.01)).grid(row=0, column=0, padx=2)
        ttk.Button(quick_frame, text="0.1s", width=6,
                   command=lambda: self.interval.set(0.1)).grid(row=0, column=1, padx=2)
        ttk.Button(quick_frame, text="0.5s", width=6,
                   command=lambda: self.interval.set(0.5)).grid(row=0, column=2, padx=2)
        ttk.Button(quick_frame, text="1s", width=6,
                   command=lambda: self.interval.set(1.0)).grid(row=0, column=3, padx=2)
        ttk.Button(quick_frame, text="2s", width=6,
                   command=lambda: self.interval.set(2.0)).grid(row=0, column=4, padx=2)
        
        # Sección 4: Tecla de Control
        section4_frame = ttk.LabelFrame(main_frame, text="Tecla Start/Stop", padding="10")
        section4_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=5)
        
        hotkey_inner_frame = ttk.Frame(section4_frame)
        hotkey_inner_frame.grid(row=0, column=0, columnspan=2)
        
        ttk.Label(hotkey_inner_frame, text="Tecla:").grid(row=0, column=0, padx=5)
        
        hotkey_options = ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "F12"]
        hotkey_combo = ttk.Combobox(hotkey_inner_frame, textvariable=self.hotkey, 
                                     values=hotkey_options, width=10, state="readonly")
        hotkey_combo.grid(row=0, column=1, padx=5)
        hotkey_combo.bind("<<ComboboxSelected>>", self.change_hotkey)
        
        # Sección 5: Control
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        self.status_label = ttk.Label(control_frame, text="● Detenido", 
                                      font=("Arial", 12, "bold"),
                                      foreground="red")
        self.status_label.grid(row=0, column=0, pady=10)
        
        button_frame = ttk.Frame(control_frame)
        button_frame.grid(row=1, column=0)
        
        self.start_button = ttk.Button(button_frame, text="▶ Iniciar (F6)", 
                                       command=self.toggle_clicking, width=15)
        self.start_button.grid(row=0, column=0, padx=5)
        
        ttk.Button(button_frame, text="❌ Salir", 
                   command=self.quit_app, width=15).grid(row=0, column=1, padx=5)
        
        # Información
        info_label = ttk.Label(main_frame, 
                              text="💡 Presiona la tecla configurada para iniciar/detener",
                              font=("Arial", 9), foreground="gray")
        info_label.grid(row=6, column=0, columnspan=2, pady=(10, 0))
        
        self.update_ui_state()
    
    def update_ui_state(self):
        """Actualiza el estado de los widgets según la configuración"""
        # Habilitar/deshabilitar entrada de tecla
        if self.click_type.get() == "keyboard":
            self.key_entry.config(state='normal')
        else:
            self.key_entry.config(state='disabled')
        
        # Habilitar/deshabilitar intervalo
        if self.click_mode.get() == "continuo":
            self.interval_spinbox.config(state='normal')
        else:
            self.interval_spinbox.config(state='disabled')
    
    def start_hotkey_listener(self):
        """Inicia el listener para la tecla de control"""
        def on_press(key):
            try:
                # Convertir la tecla presionada a string
                key_str = None
                if hasattr(key, 'name'):
                    key_str = key.name
                elif hasattr(key, 'char'):
                    key_str = key.char
                
                # Comparar con la hotkey configurada
                if key_str and key_str.lower() == self.hotkey.get().lower():
                    self.toggle_clicking()
            except AttributeError:
                pass
        
        self.hotkey_listener = keyboard.Listener(on_press=on_press)
        self.hotkey_listener.start()
    
    def change_hotkey(self, event=None):
        """Cambia la tecla de control"""
        if self.hotkey_listener:
            self.hotkey_listener.stop()
        self.start_hotkey_listener()
        self.start_button.config(text=f"▶ Iniciar ({self.hotkey.get()})")
    
    def toggle_clicking(self):
        """Alterna entre iniciar y detener el autoclicker"""
        if not self.running:
            self.start_clicking()
        else:
            self.stop_clicking()
    
    def start_clicking(self):
        """Inicia el autoclicker"""
        self.running = True
        self.status_label.config(text="● Ejecutando", foreground="green")
        self.start_button.config(text=f"⏸ Detener ({self.hotkey.get()})")
        
        # Iniciar thread de clicking
        self.click_thread = threading.Thread(target=self.click_loop, daemon=True)
        self.click_thread.start()
    
    def stop_clicking(self):
        """Detiene el autoclicker"""
        self.running = False
        self.status_label.config(text="● Detenido", foreground="red")
        self.start_button.config(text=f"▶ Iniciar ({self.hotkey.get()})")
    
    def click_loop(self):
        """Loop principal de clicking"""
        click_type = self.click_type.get()
        click_mode = self.click_mode.get()
        interval = self.interval.get()
        key_to_press = self.selected_key.get()
        
        if click_mode == "mantener":
            # Modo mantener presionado
            if click_type == "left_click":
                self.mouse_controller.press(Button.left)
            elif click_type == "right_click":
                self.mouse_controller.press(Button.right)
            elif click_type == "keyboard":
                self.keyboard_controller.press(key_to_press)
            
            # Mantener presionado hasta que se detenga
            while self.running:
                time.sleep(0.1)
            
            # Soltar al detener
            if click_type == "left_click":
                self.mouse_controller.release(Button.left)
            elif click_type == "right_click":
                self.mouse_controller.release(Button.right)
            elif click_type == "keyboard":
                self.keyboard_controller.release(key_to_press)
        
        else:
            # Modo click continuo
            while self.running:
                if click_type == "left_click":
                    self.mouse_controller.click(Button.left)
                elif click_type == "right_click":
                    self.mouse_controller.click(Button.right)
                elif click_type == "keyboard":
                    self.keyboard_controller.press(key_to_press)
                    self.keyboard_controller.release(key_to_press)
                
                time.sleep(interval)
    
    def quit_app(self):
        """Cierra la aplicación"""
        self.running = False
        if self.hotkey_listener:
            self.hotkey_listener.stop()
        self.root.quit()
        self.root.destroy()


def main():
    root = tk.Tk()
    app = AutoClicker(root)
    
    # Configurar el cierre de ventana
    root.protocol("WM_DELETE_WINDOW", app.quit_app)
    
    root.mainloop()


if __name__ == "__main__":
    main()