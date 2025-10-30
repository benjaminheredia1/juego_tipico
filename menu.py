"""
Módulo para el sistema de menús del juego.
"""

import pygame
from pgzero.builtins import Actor
from audio_config import inicializar_audio, reiniciar_audio


class Menu:
    """
    Clase para manejar los menús del juego.
    """
    
    def __init__(self):
        """Inicializa el sistema de menú."""
        self.estado = "menu_1"  # Estados: menu_1, menu_2, juego
        
        # Cargar imágenes del menú
        self.menu_1 = Actor('menu/menu_01.png')
        self.menu_1.pos = 450, 300  # Centrado en pantalla 900x600
        
        self.menu_2 = Actor('menu/menu_02.png')
        self.menu_2.pos = 450, 300
        
        # Sistema de música
        self.musica_iniciada = False
        self.musica_distorsionada = False
        
        # Efecto de parpadeo para "Presiona ESPACIO"
        self.tiempo_parpadeo = 0
        self.mostrar_texto = True
    
    def iniciar_musica_normal(self):
        """Inicia la música normal del menú."""
        if not self.musica_iniciada:
            try:
                # Usar la función de inicialización centralizada
                if inicializar_audio(frequency=44100):
                    pygame.mixer.music.load('/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/Paica en Carnaval.mp3')
                    pygame.mixer.music.play(-1)  # -1 = Loop infinito
                    pygame.mixer.music.set_volume(1.0)  # Volumen normal
                    self.musica_iniciada = True
                else:
                    print("⚠️ No se pudo inicializar el audio")
            except Exception as e:
                print(f"No se pudo cargar la música: {e}")
    
    def distorsionar_musica(self):
        """Hace la música más rápida y distorsionada."""
        if not self.musica_distorsionada:
            try:
                # Reiniciar el mixer con mayor frecuencia para acelerar el audio
                pygame.mixer.music.stop()
                
                if reiniciar_audio(frequency=132300):
                    pygame.mixer.music.load('/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/Paica en Carnaval.mp3')
                    pygame.mixer.music.play(-1)  # -1 = Loop infinito
                    pygame.mixer.music.set_volume(0.4)  # Volumen muy bajo, efecto macabro
                    self.musica_distorsionada = True
                else:
                    print("⚠️ No se pudo distorsionar la música")
            except Exception as e:
                print(f"No se pudo distorsionar la música: {e}")
    
    def detener_musica(self):
        """Detiene la música del menú."""
        try:
            import pygame.mixer
            pygame.mixer.music.stop()
        except:
            pass
    
    def actualizar(self, dt):
        """
        Actualiza el menú.
        
        Args:
            dt (float): Delta time
        """
        # Iniciar música automáticamente en el primer menú
        if self.estado == "menu_1" and not self.musica_iniciada:
            self.iniciar_musica_normal()
        
        # Actualizar parpadeo del texto
        self.tiempo_parpadeo += dt
        if self.tiempo_parpadeo >= 0.5:
            self.mostrar_texto = not self.mostrar_texto
            self.tiempo_parpadeo = 0
    
    def dibujar(self, screen):
        """
        Dibuja el menú actual.
        
        Args:
            screen: Superficie de Pygame Zero
        """
        screen.clear()
        
        if self.estado == "menu_1":
            # Dibujar primer menú
            self.menu_1.draw()
            
            # Dibujar texto parpadeante
            if self.mostrar_texto:
                screen.draw.text(
                    "PRESIONA ESPACIO PARA CONTINUAR",
                    center=(450, 500),
                    fontsize=30,
                    color="white",
                    shadow=(2, 2)
                )
        
        elif self.estado == "menu_2":
            # Dibujar segundo menú
            self.menu_2.draw()
            
            # Dibujar texto parpadeante
            if self.mostrar_texto:
                screen.draw.text(
                    "PRESIONA ESPACIO PARA INICIAR",
                    center=(450, 500),
                    fontsize=30,
                    color="white",
                    shadow=(2, 2)
                )
    
    def manejar_tecla_espacio(self):
        """
        Maneja la pulsación de la barra espaciadora.
        
        Returns:
            str: Nuevo estado después de presionar espacio
        """
        if self.estado == "menu_1":
            # Pasar al segundo menú
            self.estado = "menu_2"
            self.distorsionar_musica()
            return "menu_2"
        
        elif self.estado == "menu_2":
            # Iniciar el juego
            self.estado = "juego"
            self.detener_musica()
            return "juego"
        
        return self.estado
    
    def esta_en_menu(self):
        """
        Verifica si todavía está en algún menú.
        
        Returns:
            bool: True si está en menú, False si está en juego
        """
        return self.estado in ["menu_1", "menu_2"]
