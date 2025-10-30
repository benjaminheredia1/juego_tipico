"""
Juego principal - Don Lucho
Un juego simple con Pygame Zero usando una estructura modular.
"""

# Configuración de la ventana
WIDTH = 900  
HEIGHT = 600
TITLE = "Don Lucho - El Juego"

# Importar el controlador del juego y el menú
from game_controller import ControladorJuego
from menu import Menu

# Instancias globales
menu = None
juego = None
en_menu = True
menu_inicializado = False


def draw():
    """Función de dibujado principal de Pygame Zero."""
    global menu, menu_inicializado
    
    # Inicializar el menú la primera vez que se dibuja
    if not menu_inicializado:
        menu = Menu()
        menu_inicializado = True
    
    if en_menu:
        menu.dibujar(screen)
    else:
        juego.dibujar(screen)


def on_mouse_down(pos, button):
    """Función de manejo de clics de Pygame Zero."""
    if not en_menu:
        juego.manejar_click(pos, button)


def on_key_down(key):
    """Función de manejo de teclas de Pygame Zero."""
    global en_menu, juego
    
    if en_menu and key == keys.SPACE:
        # Manejar transición de menú
        nuevo_estado = menu.manejar_tecla_espacio()
        
        # Si se inició el juego, crear la instancia
        if nuevo_estado == "juego":
            en_menu = False
            juego = ControladorJuego()


def update(dt):
    """Función de actualización principal de Pygame Zero."""
    global menu, menu_inicializado
    
    # Inicializar el menú la primera vez que se llama update
    if not menu_inicializado:
        menu = Menu()
        menu_inicializado = True
    
    if en_menu:
        menu.actualizar(dt)
    else:
        juego.actualizar(dt)