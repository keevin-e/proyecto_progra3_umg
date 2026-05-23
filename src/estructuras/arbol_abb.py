class NodoABB:
    """
    Un nodo en el árbol de búsqueda binaria.
    Guarda un estado del tablero y su peso asociado.
    """

    def __init__(self, estado, peso=1.0):
        self.estado = estado
        self.peso = peso
        self.izquierda = None
        self.derecha = None


class ArbolABB:
    """
    Árbol de búsqueda binaria que almacena estados del tablero con sus pesos.

    Cada nodo contiene:
    - estado: string que representa el tablero (ej: "XO_X_O___")
    - peso: float que indica qué tan bueno es ese estado para la IA

    Los pesos se actualizan mediante el aprendizaje:
    - Victoria: aumentan (+1.0)
    - Derrota: disminuyen (*0.8)
    """

    def __init__(self):
        self.raiz = None

    def insertar(self, estado, peso=1.0):
        """
        Inserta un nuevo estado en el árbol con un peso inicial.
        Si el estado ya existe, no hace nada.

        Args:
            estado: string del tablero
            peso: float del peso inicial (default 1.0)
        """
        if self.raiz is None:
            self.raiz = NodoABB(estado, peso)
        else:
            self._insertar_recursivo(self.raiz, estado, peso)

    def _insertar_recursivo(self, nodo, estado, peso):
        """Inserta de forma recursiva en el árbol."""
        if estado < nodo.estado:
            if nodo.izquierda is None:
                nodo.izquierda = NodoABB(estado, peso)
            else:
                self._insertar_recursivo(nodo.izquierda, estado, peso)
        elif estado > nodo.estado:
            if nodo.derecha is None:
                nodo.derecha = NodoABB(estado, peso)
            else:
                self._insertar_recursivo(nodo.derecha, estado, peso)

    def buscar(self, estado):
        """
        Busca un estado en el árbol.

        Args:
            estado: string del tablero

        Returns:
            NodoABB si lo encuentra, None si no existe
        """
        return self._buscar_recursivo(self.raiz, estado)

    def _buscar_recursivo(self, nodo, estado):
        """Busca de forma recursiva."""
        if nodo is None:
            return None

        if estado == nodo.estado:
            return nodo
        elif estado < nodo.estado:
            return self._buscar_recursivo(nodo.izquierda, estado)
        else:
            return self._buscar_recursivo(nodo.derecha, estado)

    def obtener_todos_estados(self):
        """
        Retorna una lista con todos los nodos del árbol (en orden).

        Returns:
            list de NodoABB ordenados por estado
        """
        resultado = []
        self._recorrer_inorden(self.raiz, resultado)
        return resultado

    def _recorrer_inorden(self, nodo, resultado):
        """Recorre el árbol en orden (izquierda, raíz, derecha)."""
        if nodo is not None:
            self._recorrer_inorden(nodo.izquierda, resultado)
            resultado.append(nodo)
            self._recorrer_inorden(nodo.derecha, resultado)

