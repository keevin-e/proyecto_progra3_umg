class NodoLista:
    """Un nodo en la lista enlazada. Guarda un dato y apunta al siguiente nodo."""

    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class ListaEnlazada:
    """Lista enlazada simple. Se usa para guardar secuencias de movimientos."""

    def __init__(self):
        self.cabeza = None
        self.cantidad = 0

    def agregar(self, dato):
        """Agrega un dato al final de la lista."""
        nuevo_nodo = NodoLista(dato)

        if self.cabeza is None:
            self.cabeza = nuevo_nodo
        else:
            nodo_actual = self.cabeza
            while nodo_actual.siguiente is not None:
                nodo_actual = nodo_actual.siguiente
            nodo_actual.siguiente = nuevo_nodo

        self.cantidad += 1

    def obtener(self, indice):
        """Obtiene el dato en la posición indicada. Retorna None si no existe."""
        if indice < 0 or indice >= self.cantidad:
            return None

        nodo_actual = self.cabeza
        for i in range(indice):
            nodo_actual = nodo_actual.siguiente

        return nodo_actual.dato

    def recorrer(self):
        """Retorna una lista de Python con todos los datos (para facilitar iteración)."""
        resultado = []
        nodo_actual = self.cabeza

        while nodo_actual is not None:
            resultado.append(nodo_actual.dato)
            nodo_actual = nodo_actual.siguiente

        return resultado

    def largo(self):
        """Retorna la cantidad de elementos en la lista."""
        return self.cantidad

    def vacia(self):
        """Retorna True si la lista está vacía."""
        return self.cantidad == 0
