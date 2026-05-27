import tkinter as tk
from tkinter import messagebox
from src.juego.juego_totito import JuegoTotito
from src.aprendizaje.sistema_aprendizaje import SistemaAprendizaje


class VentanaPrincipal:
    """
    Interfaz gráfica para jugar al Tic-Tac-Toe contra la IA.

    Permite:
    - Jugar múltiples partidas
    - Ver el aprendizaje de la IA en tiempo real (pesos)
    - Volver al menú principal

    El aprendizaje es incremental dentro de la sesión (desaparece al cerrar).
    """

    def __init__(self, ventana_raiz, sistema_aprendizaje=None, callback_volver=None):
        """
        Inicializa la ventana de juego.

        Args:
            ventana_raiz: tk.Tk() window
            sistema_aprendizaje: SistemaAprendizaje (IA)
            callback_volver: función para volver al menú
        """
        self.ventana = ventana_raiz
        self.ventana.title("Totito - IA que Aprende")
        self.ventana.geometry("500x550")
        self.callback_volver = callback_volver

        if sistema_aprendizaje is not None:
            self.sistema_aprendizaje = sistema_aprendizaje
        else:
            self.sistema_aprendizaje = SistemaAprendizaje()

        self.juego = JuegoTotito(self.sistema_aprendizaje)
        self.contador_partidas = 0

        self.botones_tablero = []
        self.etiqueta_turno = None
        self.etiqueta_estado = None

        self._crear_interfaz()
        self._actualizar_tablero()

    def _crear_interfaz(self):
        """Crea todos los elementos de la interfaz."""
        marco_header = tk.Frame(self.ventana, bg="lightblue")
        marco_header.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(marco_header, text="TOTITO - IA que Aprende", font=("Arial", 14, "bold"), bg="lightblue").pack()

        self.etiqueta_turno = tk.Label(marco_header, text="Turno: X (Humano)", font=("Arial", 11), bg="lightblue")
        self.etiqueta_turno.pack()

        # Tablero 3x3
        marco_tablero = tk.Frame(self.ventana, bg="gray", padx=5, pady=5)
        marco_tablero.pack(pady=10)

        for fila in range(3):
            fila_botones = []
            for columna in range(3):
                indice = fila * 3 + columna
                boton = tk.Button(
                    marco_tablero,
                    text="",
                    font=("Arial", 28, "bold"),
                    width=5,
                    height=2,
                    bg="white",
                    command=lambda idx=indice: self._click_tablero(idx),
                )
                boton.grid(row=fila, column=columna, padx=3, pady=3)
                fila_botones.append(boton)
            self.botones_tablero.append(fila_botones)

        # Botones
        marco_botones = tk.Frame(self.ventana)
        marco_botones.pack(pady=10)

        tk.Button(marco_botones, text="Nueva Partida", command=self._nueva_partida, width=20).pack(pady=5)

        if self.callback_volver:
            tk.Button(
                marco_botones,
                text="← Volver al Menú",
                command=self._volver_menu,
                width=20,
                bg="#ffb347",
                activebackground="#ff9500",
            ).pack(pady=5)

        # Estado (muestra pesos después de cada partida)
        self.etiqueta_estado = tk.Label(
            self.ventana,
            text="Estado: Tu turno",
            font=("Arial", 9),
            bg="lightyellow",
            padx=10,
            pady=10,
            wraplength=400,
            justify=tk.LEFT,
            family="monospace"
        )
        self.etiqueta_estado.pack(fill=tk.BOTH, padx=5, pady=5)

        self.ventana.protocol("WM_DELETE_WINDOW", self._cerrar)

    def _cerrar(self):
        """Cierra la ventana."""
        self.ventana.destroy()

    def _volver_menu(self):
        """Vuelve al menú principal."""
        self.ventana.destroy()
        if self.callback_volver:
            self.callback_volver()

    def _click_tablero(self, posicion):
        """El humano hace un movimiento."""
        if not self.juego.es_turno_humano():
            self.etiqueta_estado.config(text="❌ No es tu turno o la partida terminó")
            return

        if not self.juego.hacer_movimiento_humano(posicion):
            self.etiqueta_estado.config(text="❌ Esa celda está ocupada")
            return

        self._actualizar_tablero()

        if self.juego.terminada:
            self._partida_terminada()
            return

        self.ventana.after(500, self._turno_ia)

    def _turno_ia(self):
        """Turno automático de la IA."""
        if self.juego.hacer_movimiento_ia():
            self._actualizar_tablero()

            if self.juego.terminada:
                self._partida_terminada()
        else:
            self.etiqueta_estado.config(text="❌ Error en IA")

    def _actualizar_tablero(self):
        """Redibuja el tablero en la interfaz."""
        estado = self.juego.obtener_estado_tablero()

        for fila in range(3):
            for columna in range(3):
                indice = fila * 3 + columna
                boton = self.botones_tablero[fila][columna]
                caracter = estado[indice]
                boton.config(text=caracter)

                if caracter == "X":
                    boton.config(bg="lightblue", fg="blue", state=tk.DISABLED)
                elif caracter == "O":
                    boton.config(bg="lightcoral", fg="red", state=tk.DISABLED)
                else:
                    boton.config(bg="white", fg="black", state=tk.NORMAL)

        # Actualizar etiqueta de turno
        if self.juego.terminada:
            if self.juego.ganador == "empate":
                self.etiqueta_turno.config(text="EMPATE ⚖️")
            elif self.juego.ganador == "X":
                self.etiqueta_turno.config(text="¡TÚ GANASTE! 🎉 (X)")
            else:
                self.etiqueta_turno.config(text="IA GANÓ ✓ (O)")
        else:
            self.etiqueta_turno.config(text="Turno: Humano (X)")

    def _partida_terminada(self):
        """Partida terminada. Aplica aprendizaje y muestra resultados."""
        self.contador_partidas += 1

        self.juego.aplicar_aprendizaje()

        ganador = self.juego.ganador
        if ganador == "X":
            resultado = "¡GANASTE!"
        elif ganador == "O":
            resultado = "IA GANÓ"
        else:
            resultado = "EMPATE"

        # Obtener estadísticas de aprendizaje
        stats = self.sistema_aprendizaje.obtener_estadisticas()

        msg = f"""
PARTIDA #{self.contador_partidas}: {resultado}

═════ APRENDIZAJE DE LA IA ═════
Estados almacenados: {stats['total_estados']}
Victorias IA: {stats['veces_ganadas']}

Peso máximo: {stats['peso_maximo']:.2f}
Peso mínimo: {stats['peso_minimo']:.2f}
Peso promedio: {stats['peso_promedio']:.2f}
"""

        self.etiqueta_estado.config(text=msg)
        self._actualizar_tablero()

        messagebox.showinfo("Fin de Partida", f"{resultado}\n\nHaz clic en 'Nueva Partida' para continuar.")

    def _nueva_partida(self):
        """Inicia una nueva partida."""
        self.juego.reiniciar()
        self.etiqueta_estado.config(text="Nueva partida - Tu turno")
        self._actualizar_tablero()
