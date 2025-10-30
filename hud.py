"""
Módulo para el sistema de HUD (Interfaz de Usuario).
Maneja la visualización de vida, mana y estadísticas del jugador.
"""

from pgzero.builtins import Actor
import pygame


class HUD:
    """
    Clase que maneja la interfaz de usuario del juego.
    """
    
    def __init__(self):
        """Inicializa el sistema de HUD."""
        self.inicializado = False
        self.contenedor = None
        self.barra_vida = None
        self.barra_mana = None
        
        # Escala del HUD (hacer más grande)
        self.escala = 2.5  # 250% del tamaño original (2.5 veces más grande)
        
        # Posiciones del HUD
        self.hud_x = 20
        self.hud_y = 20
        
        # Offsets de las barras dentro del contenedor (se escalarán también)
        self.vida_offset_x = 26
        self.vida_offset_y = 3
        self.mana_offset_x = 25
        self.mana_offset_y = 12
    
    def inicializar(self):
        """Inicializa las imágenes del HUD."""
        if not self.inicializado:
            self.contenedor = Actor('hud/contenedor_informacion')
            self.barra_vida = Actor('hud/vida')
            self.barra_mana = Actor('hud/mana')
            
            # Escalar las imágenes
            self._escalar_imagenes()
            
            self.inicializado = True
    
    def _escalar_imagenes(self):
        """Escala las imágenes del HUD según el factor de escala."""
        # Escalar contenedor
        nuevo_ancho = int(self.contenedor.width * self.escala)
        nuevo_alto = int(self.contenedor.height * self.escala)
        self.contenedor._surf = pygame.transform.smoothscale(
            self.contenedor._surf, 
            (nuevo_ancho, nuevo_alto)
        )
        self.contenedor._update_pos()
        
        # Escalar barra de vida
        nuevo_ancho = int(self.barra_vida.width * self.escala)
        nuevo_alto = int(self.barra_vida.height * self.escala)
        self.barra_vida._surf = pygame.transform.smoothscale(
            self.barra_vida._surf,
            (nuevo_ancho, nuevo_alto)
        )
        self.barra_vida._update_pos()
        
        # Escalar barra de mana
        nuevo_ancho = int(self.barra_mana.width * self.escala)
        nuevo_alto = int(self.barra_mana.height * self.escala)
        self.barra_mana._surf = pygame.transform.smoothscale(
            self.barra_mana._surf,
            (nuevo_ancho, nuevo_alto)
        )
        self.barra_mana._update_pos()
    
    def dibujar(self, screen, jugador, enemigos_vivos):
        """
        Dibuja el HUD en la pantalla.
        
        Args:
            screen: Superficie de Pygame Zero
            jugador: Personaje del jugador
            enemigos_vivos (int): Cantidad de enemigos vivos
        """
        # Inicializar si es necesario
        self.inicializar()
        
        # Dibujar el contenedor
        screen.blit(self.contenedor._surf, (self.hud_x, self.hud_y))
        
        # Calcular porcentajes
        vida_porcentaje = jugador.energia / 100.0
        mana_porcentaje = 1.0  # 100% por ahora
        
        # Calcular anchos actuales
        vida_ancho_actual = int(self.barra_vida.width * vida_porcentaje)
        mana_ancho_actual = int(self.barra_mana.width * mana_porcentaje)
        
        # Posiciones absolutas de las barras (escaladas)
        vida_x = self.hud_x + int(self.vida_offset_x * self.escala)
        vida_y = self.hud_y + int(self.vida_offset_y * self.escala)
        mana_x = self.hud_x + int(self.mana_offset_x * self.escala)
        mana_y = self.hud_y + int(self.mana_offset_y * self.escala)
        
        # Dibujar barra de vida
        if vida_ancho_actual > 0:
            vida_surface = self.barra_vida._surf
            vida_recortada = vida_surface.subsurface(
                pygame.Rect(0, 0, vida_ancho_actual, self.barra_vida.height)
            )
            screen.blit(vida_recortada, (vida_x, vida_y))
        
        # Dibujar barra de mana
        if mana_ancho_actual > 0:
            mana_surface = self.barra_mana._surf
            mana_recortada = mana_surface.subsurface(
                pygame.Rect(0, 0, mana_ancho_actual, self.barra_mana.height)
            )
            screen.blit(mana_recortada, (mana_x, mana_y))
        
   
   