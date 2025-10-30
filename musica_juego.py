"""
Módulo para manejar la música dinámica del juego.
"""

import pygame.mixer
import random
from audio_config import inicializar_audio, reiniciar_audio


class MusicaJuego:
    """
    Clase para manejar la música del juego que responde a eventos de combate.
    """
    
    def __init__(self):
        """Inicializa el sistema de música del juego."""
        self.canciones = [
            '/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/Ametauna.mp3',
            '/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/El Aguilillo.mp3',
            '/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/El Carretero.mp3',
            '/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/Sombrero de sao.mp3',
            '/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/Viva Santa Cruz.mp3'
        ]
        
        self.cancion_actual = None
        self.musica_iniciada = False
        self.velocidad_normal = 44100
        self.velocidad_acelerada = 441000  # 10x más rápido
        
        # Sistema de aceleración temporal
        self.esta_acelerada = False
        self.tiempo_aceleracion = 0
        self.duracion_aceleracion = 10.0  # Duración fija de aceleración en segundos
        self.tiempo_espera = 0
        self.tiempo_espera_max = 5.0  # 5 segundos de espera
        self.esperando = False
    
    def iniciar_musica(self):
        """Inicia la música del juego con una canción aleatoria."""
        if not self.musica_iniciada:
            try:
                if inicializar_audio(frequency=self.velocidad_normal):
                    self.cancion_actual = random.choice(self.canciones)
                    pygame.mixer.music.load(self.cancion_actual)
                    pygame.mixer.music.play(-1)  # Loop infinito
                    pygame.mixer.music.set_volume(0.4)
                    self.musica_iniciada = True
                    print(f"Música iniciada: {self.cancion_actual.split('/')[-1]}")
                else:
                    print("⚠️ No se pudo inicializar el audio para la música")
            except Exception as e:
                print(f"Error al iniciar música: {e}")
    
    def acelerar_musica(self):
        """Acelera la música a 10x cuando hay combate."""
        if not self.esta_acelerada and not self.esperando:
            try:
                # Guardar posición actual
                pos = pygame.mixer.music.get_pos() / 1000.0
                
                # Reiniciar con velocidad acelerada
                pygame.mixer.music.stop()
                
                if reiniciar_audio(frequency=self.velocidad_acelerada):
                    pygame.mixer.music.load(self.cancion_actual)
                    pygame.mixer.music.play(0, pos)  # Reproducir UNA VEZ (no loop) desde posición actual
                    pygame.mixer.music.set_volume(0.1)  # Volumen más bajo cuando está acelerada
                    
                    self.esta_acelerada = True
                    self.tiempo_aceleracion = 0
                    print("¡Música acelerada 10x!")
                else:
                    print("⚠️ No se pudo acelerar la música")
            except Exception as e:
                print(f"Error al acelerar música: {e}")
    
    def cambiar_cancion_especifica(self, nombre_cancion):
        """
        Cambia a una canción específica.
        
        Args:
            nombre_cancion (str): Nombre del archivo de música (ej: 'batalla_jefe.mp3')
        """
        try:
            # Construir ruta completa
            ruta_cancion = f'/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/{nombre_cancion}'
            
            # Detener música actual
            pygame.mixer.music.stop()
            
            # Reiniciar audio a velocidad normal
            if reiniciar_audio(frequency=self.velocidad_normal):
                pygame.mixer.music.load(ruta_cancion)
                pygame.mixer.music.play(-1)  # Loop infinito
                pygame.mixer.music.set_volume(0.6)  # Volumen alto para música épica
                
                self.cancion_actual = ruta_cancion
                self.esta_acelerada = False
                self.esperando = False
                self.tiempo_espera = 0
                print(f"🎵 Música épica iniciada: {nombre_cancion}")
            else:
                print(f"⚠️ No se pudo cargar la música: {nombre_cancion}")
        except Exception as e:
            print(f"Error al cambiar música: {e}")
    
    def volver_velocidad_normal(self):
        """Vuelve la música a velocidad normal después de la espera."""
        if self.esperando:  # Cambiar condición - solo si está esperando
            try:
                # Cargar nueva canción aleatoria al volver a normal
                self.cancion_actual = random.choice(self.canciones)
                
                # Reiniciar con velocidad normal y loop infinito
                pygame.mixer.music.stop()
                
                if reiniciar_audio(frequency=self.velocidad_normal):
                    pygame.mixer.music.load(self.cancion_actual)
                    pygame.mixer.music.play(-1)  # Loop infinito al volver a normal
                    pygame.mixer.music.set_volume(0.4)
                    
                    self.esta_acelerada = False
                    self.esperando = False
                    self.tiempo_espera = 0
                    print(f"Música volvió a velocidad normal: {self.cancion_actual.split('/')[-1]}")
                else:
                    print("⚠️ No se pudo normalizar la música")
            except Exception as e:
                print(f"Error al normalizar música: {e}")
    
    def evento_combate(self):
        """Se llama cuando el jugador golpea o es golpeado."""
        if not self.esperando:
            self.acelerar_musica()
    
    def actualizar(self, dt):
        """
        Actualiza el sistema de música.
        
        Args:
            dt (float): Delta time
        """
        if self.esta_acelerada:
            self.tiempo_aceleracion += dt
            
            # Después de 10 segundos acelerado, pasar a espera
            if self.tiempo_aceleracion >= self.duracion_aceleracion:
                print(f"Aceleración completada ({self.tiempo_aceleracion:.2f}s), iniciando espera de 5s...")
                self.esperando = True
                self.esta_acelerada = False
                self.tiempo_espera = 0
        
        if self.esperando:
            self.tiempo_espera += dt
            
            # Después de 5 segundos, volver a velocidad normal
            if self.tiempo_espera >= self.tiempo_espera_max:
                print(f"Espera completada ({self.tiempo_espera:.2f}s), volviendo a normal...")
                self.volver_velocidad_normal()
    
    def detener(self):
        """Detiene la música del juego."""
        try:
            pygame.mixer.music.stop()
            self.musica_iniciada = False
        except:
            pass
