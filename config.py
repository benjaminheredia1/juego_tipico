"""
Configuración del juego.
Contiene todas las constantes y configuraciones.
"""

# Configuración de la ventana
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
FULLSCREEN = True
WINDOW_TITLE = "Don Lucho - El Juego"

# Colores
COLOR_FONDO = (135, 206, 235)  # Azul cielo
COLOR_TEXTO = (255, 255, 255)  # Blanco
COLOR_UI = (0, 0, 0)  # Negro

# Configuración de personajes
VELOCIDAD_DON_LUCHO = 10
ENERGIA_INICIAL = 100
PUNTOS_INICIALES = 0

# Configuración de animación
TIEMPO_ENTRE_FRAMES = 0.1
DURACION_VOLTEO = 0.3

# Configuración de enemigos
VELOCIDAD_ENEMIGOS = 3
RANGO_DETECCION_ENEMIGOS = 100

# Controles
CONTROLES = {
    'IZQUIERDA': ['left', 'a'],
    'DERECHA': ['right', 'd'],
    'ARRIBA': ['up', 'w'],
    'ABAJO': ['down', 's'],
    'ATACAR': ['e']
}
