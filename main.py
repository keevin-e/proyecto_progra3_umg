#!/usr/bin/env python3
import sys

sys.path.insert(0, '.')

from src.aprendizaje.sistema_aprendizaje import SistemaAprendizaje
from src.interfaz_grafica.menu_principal import MenuPrincipal

if __name__ == "__main__":
    sistema = SistemaAprendizaje()
    menu = MenuPrincipal(sistema)
    menu.iniciar()

