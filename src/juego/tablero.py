class Tablero:
    """
    Representa el tablero 3x3 de Tic-Tac-Toe.

    El estado se almacena como string de 9 caracteres:
    - "_": celda vacía
    - "X": humano
    - "O": IA

    Posiciones:  0 1 2
                 3 4 5
                 6 7 8
    """

    def __init__(self):
        self.estado = "_________"

    def hacer_movimiento(self, posicion, jugador):
        """
        Coloca una marca en la posición indicada.

        Args:
            posicion: int (0-8)
            jugador: "X" o "O"

        Returns:
            bool: True si fue válido, False si no (celda ocupada o fuera de rango)
        """
        if posicion < 0 or posicion > 8:
            return False

        if self.estado[posicion] != "_":
            return False

        lista_estado = list(self.estado)
        lista_estado[posicion] = jugador
        self.estado = "".join(lista_estado)

        return True

    def celdas_vacias(self):
        """
        Retorna una lista de posiciones vacías.

        Returns:
            list: posiciones (0-8) que están vacías
        """
        vacias = []
        for i in range(9):
            if self.estado[i] == "_":
                vacias.append(i)
        return vacias

    def verificar_ganador(self):
        """
        Verifica si hay ganador o empate.

        Returns:
            str: "X" si humano ganó, "O" si IA ganó, "empate", o None si sigue
        """
        estado = self.estado

        lineas = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],
            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],
            [0, 4, 8],
            [2, 4, 6],
        ]

        for linea in lineas:
            a, b, c = linea
            if (
                estado[a] == estado[b] == estado[c]
                and estado[a] != "_"
            ):
                return estado[a]

        if "_" not in estado:
            return "empate"

        return None

    def reiniciar(self):
        """Limpia el tablero para una nueva partida."""
        self.estado = "_________"

    def obtener_estado(self):
        """Retorna el string del estado actual."""
        return self.estado

    def mostrar(self):
        """Retorna una representación visual del tablero."""
        estado = self.estado
        linea_divisor = "---------"
        fila1 = f" {estado[0]} | {estado[1]} | {estado[2]} "
        fila2 = f" {estado[3]} | {estado[4]} | {estado[5]} "
        fila3 = f" {estado[6]} | {estado[7]} | {estado[8]} "

        return f"{fila1}\n{linea_divisor}\n{fila2}\n{linea_divisor}\n{fila3}"

