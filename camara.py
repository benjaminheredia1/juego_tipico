"""
Módulo para el sistema de cámara.
Maneja el desplazamiento de la vista para seguir al jugador.
"""

import pygame


class Camara:
    """
    Clase que maneja el sistema de cámara del juego.
    """
    
    def __init__(self, nivel_ancho, nivel_alto, pantalla_ancho, pantalla_alto):
        """
        Inicializa la cámara.
        
        Args:
            nivel_ancho (int): Ancho total del nivel
            nivel_alto (int): Alto total del nivel
            pantalla_ancho (int): Ancho de la ventana
            pantalla_alto (int): Alto de la ventana
        """
        self.nivel_ancho = nivel_ancho
        self.nivel_alto = nivel_alto
        self.pantalla_ancho = pantalla_ancho
        self.pantalla_alto = pantalla_alto
        
        # Posición de la cámara
        self.x = 0
        self.y = 0
    
    def actualizar(self, objetivo_x, objetivo_y):
        """
        Actualiza la posición de la cámara para seguir un objetivo.
        
        Args:
            objetivo_x (float): Posición X del objetivo (jugador)
            objetivo_y (float): Posición Y del objetivo (jugador)
        """
        # Centrar la cámara en el objetivo
        self.x = objetivo_x - self.pantalla_ancho // 2
        self.y = objetivo_y - self.pantalla_alto // 2
        
        # Limitar la cámara a los bordes del nivel
        self.x = max(0, min(self.x, self.nivel_ancho - self.pantalla_ancho))
        
        # Para niveles muy altos (verticales), permitir que la cámara muestre el personaje centrado
        # incluso si está cerca del límite inferior
        if self.nivel_alto > 20000:  # Nivel vertical (Nivel 2)
            # Limitar pero con más flexibilidad para mostrar al personaje
            limite_y_max = self.nivel_alto - self.pantalla_alto
            self.y = max(0, min(self.y, limite_y_max))
        else:  # Nivel horizontal (Nivel 1)
            self.y = max(0, min(self.y, self.nivel_alto - self.pantalla_alto))
    
    def aplicar_a_posicion(self, x, y):
        """
        Convierte una posición del mundo a posición en pantalla.
        
        Args:
            x (float): Posición X en el mundo
            y (float): Posición Y en el mundo
            
        Returns:
            tuple: (x_pantalla, y_pantalla)
        """
        return (x - self.x, y - self.y)
    
    def dibujar_sprite(self, screen, actor, voltear=False):
        """
        Dibuja un sprite en la posición correcta según la cámara.
        
        Args:
            screen: Superficie de Pygame Zero
            actor: Actor a dibujar
            voltear (bool): Si debe voltear el sprite horizontalmente
        """
        # Calcular posición en pantalla
        x_pantalla, y_pantalla = self.aplicar_a_posicion(actor.x, actor.y)
        
        # Obtener la superficie del actor
        surface = actor._surf
        
        # Voltear si es necesario
        if voltear:
            surface = pygame.transform.flip(surface, True, False)
        
        # Dibujar en pantalla
        screen.blit(
            surface,
            (x_pantalla - actor.width // 2, y_pantalla - actor.height // 2)
        )
