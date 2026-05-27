import tkinter as tk
from tkinter import messagebox
from src.interfaz_grafica.ventana_principal import VentanaPrincipal


INTEGRANTES = [
    {"nombre": "Kevin Eduardo Ruiz Alvarez", "carnet": "9490-25-10092", "seccion": "B"},
]


class MenuPrincipal:
    def __init__(self, sistema_aprendizaje):
        self.sistema = sistema_aprendizaje

        self.ventana = tk.Tk()
        self.ventana.title("Tres en Raya - Menú Principal")
        self.ventana.geometry("420x520")
        self.ventana.resizable(False, False)
        self.ventana.configure(bg="#f0f0f0")

        self._construir_ui()

    def _construir_ui(self):
        tk.Label(
            self.ventana,
            text="TRES EN RAYA",
            font=("Arial", 22, "bold"),
            bg="#f0f0f0",
        ).pack(pady=(25, 5))

        tk.Label(
            self.ventana,
            text="Sistema de Aprendizaje con IA",
            font=("Arial", 11),
            bg="#f0f0f0",
            fg="gray",
        ).pack()

        tk.Frame(self.ventana, height=2, bg="#cccccc").pack(fill="x", padx=30, pady=15)

        opciones = [
            ("1. Entrenar manualmente", self._entrenar_manual),
            ("2. Entrenar automáticamente", self._entrenar_auto),
            ("3. Ver historial de partidas", self._ver_historial),
            ("4. Iteraciones para victoria", self._consultar_iteraciones),
            ("5. Limpiar / Reiniciar sistema", self._limpiar),
            ("6. Integrantes del grupo", self._ver_integrantes),
        ]

        for texto, comando in opciones:
            tk.Button(
                self.ventana,
                text=texto,
                command=comando,
                width=32,
                height=2,
                font=("Arial", 11),
                relief="flat",
                bg="#4a90d9",
                fg="white",
                activebackground="#357abd",
                cursor="hand2",
            ).pack(pady=4)

    def _entrenar_manual(self):
        """Abre la ventana de juego manual."""
        self.ventana.withdraw()
        ventana_juego = tk.Tk()
        app = VentanaPrincipal(
            ventana_juego,
            sistema_aprendizaje=self.sistema,
            callback_volver=self._volver_del_juego,
        )
        ventana_juego.mainloop()

    def _volver_del_juego(self):
        """Callback cuando vuelve del juego."""
        self.ventana.deiconify()

    def _entrenar_auto(self):
        messagebox.showinfo("Próximamente", "Entrenamiento automático — en desarrollo")

    def _ver_historial(self):
        messagebox.showinfo("Próximamente", "Historial de partidas — en desarrollo")

    def _consultar_iteraciones(self):
        messagebox.showinfo("Próximamente", "Iteraciones para victoria — en desarrollo")

    def _limpiar(self):
        messagebox.showinfo("Próximamente", "Limpiar sistema — en desarrollo")

    def _ver_integrantes(self):
        lineas = ["INTEGRANTES DEL GRUPO\n"]
        for i in self.INTEGRANTES:
            lineas.append(f"Nombre:  {i['nombre']}")
            lineas.append(f"Carnet:  {i['carnet']}")
            lineas.append(f"Sección: {i['seccion']}\n")
        messagebox.showinfo("Integrantes", "\n".join(lineas))

    INTEGRANTES = INTEGRANTES

    def iniciar(self):
        self.ventana.mainloop()

