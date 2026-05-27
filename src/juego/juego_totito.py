from src.juego.tablero import Tablero
from src.estructuras.lista_enlazada import ListaEnlazada


class JuegoTotito:
    """
    Controla una partida de Tic-Tac-Toe entre humano (X) e IA (O).

    Responsabilidades:
    - Gestionar el turno (X → O)
    - Validar movimientos en el tablero
    - Registrar movimientos de la IA para el aprendizaje
    - Aplicar refuerzo positivo (victoria) o negativo (derrota)
    """

    def __init__(self, sistema_aprendizaje=None):
        self.tablero = Tablero()
        self.turno = "X"
        self.terminada = False
        self.ganador = None
        self.movimientos_ia = ListaEnlazada()
        self.movimientos_humano = ListaEnlazada()
        self.sistema_aprendizaje = sistema_aprendizaje

    def hacer_movimiento_humano(self, posicion):
        """
        El humano (X) hace un movimiento.

        Args:
            posicion: int (0-8) de la celda

        Returns:
            bool: True si fue válido, False si no
        """
        if self.terminada:
            return False

        if self.turno != "X":
            return False

        if not self.tablero.hacer_movimiento(posicion, "X"):
            return False

        self.movimientos_humano.agregar(self.tablero.obtener_estado())
        self.turno = "O"
        self._verificar_fin()

        return True

    def hacer_movimiento_ia(self):
        """
        La IA (O) elige y hace su movimiento basado en los pesos del ABB.

        Returns:
            bool: True si fue válido, False si no
        """
        if self.terminada:
            return False

        if self.turno != "O":
            return False

        if self.sistema_aprendizaje is None:
            return False

        posicion, estado_nuevo = self.sistema_aprendizaje.elegir_movimiento(
            self.tablero
        )

        if posicion is None:
            return False

        self.movimientos_ia.agregar(estado_nuevo)

        self.tablero.hacer_movimiento(posicion, "O")
        self.turno = "X"
        self._verificar_fin()

        return True

    def _verificar_fin(self):
        """Verifica si la partida terminó (alguien ganó o empate)."""
        ganador = self.tablero.verificar_ganador()

        if ganador is not None:
            self.terminada = True
            self.ganador = ganador

    def es_turno_humano(self):
        """Retorna True si es turno del humano y la partida está activa."""
        return self.turno == "X" and not self.terminada

    def obtener_estado_tablero(self):
        """Retorna el estado actual del tablero como string."""
        return self.tablero.obtener_estado()

    def aplicar_aprendizaje(self):
        """
        Aplica refuerzo según el resultado de la partida.

        - Victoria (O gana): refuerzo positivo (+1.0 peso)
        - Derrota (X gana): refuerzo negativo (*0.8 peso)
        - Empate: sin cambios
        """
        if self.sistema_aprendizaje is None:
            return

        movimientos = self.movimientos_ia.recorrer()

        if self.ganador == "O":
            self.sistema_aprendizaje.aprender(movimientos)
        elif self.ganador == "X":
            self.sistema_aprendizaje.penalizar(movimientos)

    def reiniciar(self):
        """Limpia para una nueva partida."""
        self.tablero.reiniciar()
        self.turno = "X"
        self.terminada = False
        self.ganador = None
        self.movimientos_ia = ListaEnlazada()
        self.movimientos_humano = ListaEnlazada()

