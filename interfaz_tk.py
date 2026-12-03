import sys
import threading
import tkinter as tk
from tkinter import scrolledtext, messagebox

import config
from generacion_datos import ejecutar_generacion_datos
from modelo_random_forest import ejecutar_random_forest
from modelo_kmeans import ejecutar_kmeans
from modelo_cnn import ejecutar_cnn
from verificacion import ejecutar_verificacion


class ConsolaRedirector:
    def __init__(self, text_widget):
        self.text_widget = text_widget

    def write(self, texto):
        self.text_widget.after(0, self._escribir, texto)

    def _escribir(self, texto):
        self.text_widget.configure(state="normal")
        self.text_widget.insert(tk.END, texto)
        self.text_widget.see(tk.END)
        self.text_widget.configure(state="disabled")

    def flush(self):
        pass


class InterfazLogistica(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("LOGISTICA MEXICANA S.A. DE C.V. - Sistema Inteligente de Distribucion")
        self.geometry("880x620")
        self.configure(bg="#f0f2f5")

        self._crear_widgets()

        sys.stdout = ConsolaRedirector(self.txt_salida)
        sys.stderr = ConsolaRedirector(self.txt_salida)

        print("=" * 65)
        print("SISTEMA INTELIGENTE DE LOGISTICA")
        print("LOGISTICA MEXICANA S.A. DE C.V.")
        print("=" * 65)
        print("Sistema modular listo. Presiona un boton para iniciar.\n")

    def _crear_widgets(self):
        # Encabezado
        lbl_titulo = tk.Label(
            self,
            text="LOGISTICA MEXICANA S.A. DE C.V.",
            font=("Arial", 15, "bold"),
            bg="#1b365d",
            fg="white",
            pady=12
        )
        lbl_titulo.pack(fill=tk.X)

        # Frame de botones individuales
        frame_modulos = tk.Frame(self, bg="#f0f2f5", pady=10)
        frame_modulos.pack(fill=tk.X, padx=15)

        self.botones = []
        actividades = [
            ("1. Generacion de Datos", self.iniciar_act1),
            ("2. Random Forest", self.iniciar_act2),
            ("3. K-Means", self.iniciar_act3),
            ("4. CNN", self.iniciar_act4),
            ("5. Verificacion", self.iniciar_act5),
        ]

        for col, (texto, accion) in enumerate(actividades):
            btn = tk.Button(
                frame_modulos,
                text=texto,
                command=accion,
                font=("Arial", 9, "bold"),
                bg="#2c5282",
                fg="white",
                padx=8,
                pady=6
            )
            btn.grid(row=0, column=col, padx=4, sticky="ew")
            frame_modulos.columnconfigure(col, weight=1)
            self.botones.append(btn)

        # Frame boton ejecutar todo y limpiar
        frame_control = tk.Frame(self, bg="#f0f2f5", pady=5)
        frame_control.pack(fill=tk.X, padx=15)

        self.btn_ejecutar_todo = tk.Button(
            frame_control,
            text="EJECUTAR TODAS LAS ACTIVIDADES (1 A 5)",
            command=self.iniciar_todo,
            font=("Arial", 10, "bold"),
            bg="#2f855a",
            fg="white",
            pady=8
        )
        self.btn_ejecutar_todo.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8))
        self.botones.append(self.btn_ejecutar_todo)

        btn_limpiar = tk.Button(
            frame_control,
            text="Limpiar Consola",
            command=self.limpiar_consola,
            font=("Arial", 9),
            bg="#718096",
            fg="white",
            padx=12,
            pady=8
        )
        btn_limpiar.pack(side=tk.RIGHT)

        # Etiqueta de estado
        self.lbl_estado = tk.Label(
            self,
            text="Estado: En espera",
            font=("Arial", 9, "bold"),
            bg="#f0f2f5",
            fg="#2d3748",
            anchor="w"
        )
        self.lbl_estado.pack(fill=tk.X, padx=15, pady=(5, 2))

        # Area de salida (consola)
        self.txt_salida = scrolledtext.ScrolledText(
            self,
            wrap=tk.WORD,
            font=("Consolas", 9),
            bg="#1a202c",
            fg="#e2e8f0",
            state="disabled",
            padx=10,
            pady=10
        )
        self.txt_salida.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))

    def limpiar_consola(self):
        self.txt_salida.configure(state="normal")
        self.txt_salida.delete("1.0", tk.END)
        self.txt_salida.configure(state="disabled")

    def _estado_botones(self, estado):
        for btn in self.botones:
            btn.configure(state=estado)

    def _correr_hilo(self, descripcion, funcion):
        def tarea():
            self.after(0, lambda: self._estado_botones("disabled"))
            self.after(0, lambda: self.lbl_estado.configure(text=f"Estado: Ejecutando {descripcion}..."))
            try:
                funcion()
                self.after(0, lambda: self.lbl_estado.configure(text=f"Estado: {descripcion} finalizada."))
            except Exception as e:
                print(f"\nERROR: {e}")
                self.after(0, lambda: self.lbl_estado.configure(text="Estado: Error en ejecucion"))
                self.after(0, lambda: messagebox.showerror("Error", str(e)))
            finally:
                self.after(0, lambda: self._estado_botones("normal"))

        threading.Thread(target=tarea, daemon=True).start()

    def iniciar_act1(self):
        self._correr_hilo("Actividad 1 - Generacion de Datos", ejecutar_generacion_datos)

    def iniciar_act2(self):
        self._correr_hilo("Actividad 2 - Random Forest", ejecutar_random_forest)

    def iniciar_act3(self):
        self._correr_hilo("Actividad 3 - K-Means", ejecutar_kmeans)

    def iniciar_act4(self):
        self._correr_hilo("Actividad 4 - CNN", ejecutar_cnn)

    def iniciar_act5(self):
        self._correr_hilo("Actividad 5 - Verificacion", ejecutar_verificacion)

    def iniciar_todo(self):
        def ejecutar_pipeline():
            ejecutar_generacion_datos()
            ejecutar_random_forest()
            ejecutar_kmeans()
            ejecutar_cnn()
            ejecutar_verificacion()
            self.after(0, lambda: messagebox.showinfo(
                "Finalizado",
                "TODAS LAS VALIDACIONES FUERON CORRECTAS.\nPROYECTO FINALIZADO."
            ))

        self._correr_hilo("Todas las actividades (1 a 5)", ejecutar_pipeline)


if __name__ == "__main__":
    app = InterfazLogistica()
    app.mainloop()