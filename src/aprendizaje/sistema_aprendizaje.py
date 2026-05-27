import random
from src.estructuras.arbol_abb import ArbolABB


class SistemaAprendizaje:
    """
    Gestiona el aprendizaje de la IA mediante pesos almacenados en un árbol ABB.

    Cada estado del tablero tiene un peso que indica qué tan bueno es ese movimiento.
    - Peso inicial: 1.0 (neutral)
    - Después de victoria: aumenta (+1.0)
    - Después de derrota: disminuye (*0.8)

    La IA siempre elige el movimiento con el MAYOR peso.
    """

    def __init__(self):
        self.arbol_movimientos = ArbolABB()
        self.cantidad_aprendizajes = 0
        self.cache_pesos = {}

    def elegir_movimiento(self, tablero):
        """
        Elige el movimiento con MAYOR peso del árbol.

        Args:
            tablero: Tablero actual del juego

        Returns:
            (posicion, nuevo_estado) del mejor movimiento, o (None, None) si no hay celdas
        """
        estado_actual = tablero.obtener_estado()
        vacias = tablero.celdas_vacias()

        if len(vacias) == 0:
            return None, None

        movimientos = []
        mejor_peso = -1

        for posicion in vacias:
            lista_estado = list(estado_actual)
            lista_estado[posicion] = "O"
            nuevo_estado = "".join(lista_estado)

            if nuevo_estado in self.cache_pesos:
                peso = self.cache_pesos[nuevo_estado]
            else:
                peso = self._obtener_peso_con_cache(nuevo_estado)

            movimientos.append((posicion, nuevo_estado, peso))

            if peso > mejor_peso:
                mejor_peso = peso

        # Elegir uno al azar entre los mejores (si hay empate)
        mejores_movimientos = [m for m in movimientos if m[2] == mejor_peso]
        elegido = random.choice(mejores_movimientos)
        return elegido[0], elegido[1]

    def _obtener_peso_con_cache(self, estado):
        """
        Obtiene el peso de un estado. Si no existe, lo crea con peso 1.0.

        Args:
            estado: String del tablero

        Returns:
            float: Peso del estado
        """
        nodo = self.arbol_movimientos.buscar(estado)

        if nodo is None:
            self.arbol_movimientos.insertar(estado, 1.0)
            nodo = self.arbol_movimientos.buscar(estado)

        peso = nodo.peso
        self.cache_pesos[estado] = peso
        return peso

    def aprender(self, movimientos_ia):
        """
        Refuerza los estados que llevaron a victoria.
        Aumenta el peso de cada estado usado.

        Args:
            movimientos_ia: Lista de estados que la IA usó en la partida ganada
        """
        if len(movimientos_ia) == 0:
            return

        incremento = 1.0

        for estado in movimientos_ia:
            nodo = self.arbol_movimientos.buscar(estado)
            if nodo is None:
                self.arbol_movimientos.insertar(estado, 1.0)
                nodo = self.arbol_movimientos.buscar(estado)

            nodo.peso += incremento
            self.cache_pesos[estado] = nodo.peso

        self.cantidad_aprendizajes += 1

    def penalizar(self, movimientos_ia):
        """
        Penaliza los estados que llevaron a derrota.
        Disminuye el peso de cada estado usado.

        Args:
            movimientos_ia: Lista de estados que la IA usó en la partida perdida
        """
        if len(movimientos_ia) == 0:
            return

        for estado in movimientos_ia:
            nodo = self.arbol_movimientos.buscar(estado)
            if nodo is None:
                self.arbol_movimientos.insertar(estado, 1.0)
                nodo = self.arbol_movimientos.buscar(estado)

            nodo.peso *= 0.8
            self.cache_pesos[estado] = nodo.peso

    def obtener_estadisticas(self):
        """
        Retorna estadísticas sobre los pesos aprendidos.

        Returns:
            dict: {
                total_estados: int - cantidad de estados en el árbol,
                peso_maximo: float - peso máximo encontrado,
                peso_minimo: float - peso mínimo encontrado,
                peso_promedio: float - promedio de pesos,
                veces_ganadas: int - cantidad de victorias de la IA
            }
        """
        nodos = self.arbol_movimientos.obtener_todos_estados()

        total_nodos = len(nodos)
        pesos = [nodo.peso for nodo in nodos]

        if len(pesos) > 0:
            peso_maximo = max(pesos)
            peso_minimo = min(pesos)
            peso_promedio = sum(pesos) / len(pesos)
        else:
            peso_maximo = 1.0
            peso_minimo = 1.0
            peso_promedio = 1.0

        return {
            "total_estados": total_nodos,
            "peso_maximo": peso_maximo,
            "peso_minimo": peso_minimo,
            "peso_promedio": peso_promedio,
            "veces_ganadas": self.cantidad_aprendizajes,
        }

    def obtener_cantidad_aprendizajes(self):
        """Retorna cantidad de victorias."""
        return self.cantidad_aprendizajes

    def reiniciar_pesos(self):
        """Limpia toda la estructura de pesos (reinicia el aprendizaje)."""
        self.arbol_movimientos = ArbolABB()
        self.cache_pesos = {}
        self.cantidad_aprendizajes = 0




