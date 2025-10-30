"""
Módulo para la gestión de enemigos.
Maneja la creación, actualización y eliminación de enemigos.
"""

from personajes import PapeleoAndante, JefeNivel1
from spawn_manager import SpawnManager
import pygame


class GestorEnemigos:
    """
    Clase que gestiona todos los enemigos del juego.
    """
    
    def __init__(self):
        """Inicializa el gestor de enemigos."""
        self.enemigos = []
        self.spawn_manager = SpawnManager(nivel_ancho=9000)  # Nivel corto
        self.jefe = None  # Referencia al jefe del nivel
        self.jefe_spawneado = False
        self.jefe_derrotado = False  # Flag para saber si el jefe fue derrotado
    
    def crear_enemigos_nivel_1(self):
        """Crea los enemigos iniciales para el nivel 1."""
        self.enemigos.clear()
        
        # Crear menos enemigos para un nivel más corto
        import random
        
        # Crear enemigos cada 800 píxeles aproximadamente
        for x in range(1000, 8000, 800):
            # Variar la posición exacta aleatoriamente
            pos_x = x + random.randint(-200, 200)
            velocidad = random.uniform(1.5, 2.5)
            self.enemigos.append(PapeleoAndante(pos_x, 450, velocidad=velocidad))
        
        # Agregar algunos enemigos extra cercanos al inicio
        for i in range(3):
            pos_x = random.randint(1500, 3000)
            velocidad = random.uniform(1.5, 2.5)
            self.enemigos.append(PapeleoAndante(pos_x, 450, velocidad=velocidad))
    
    def actualizar_spawn(self, dt, posicion_jugador_x, oleada_activa=False):
        """
        Actualiza el sistema de spawn de enemigos.
        
        Args:
            dt (float): Delta time
            posicion_jugador_x (float): Posición X del jugador
            oleada_activa (bool): Si hay una oleada activa (para no spawnear enemigos normales)
        """
        # Spawnear jefe si el jugador llega al final del nivel
        if not self.jefe_spawneado and posicion_jugador_x >= 50000:
            self.spawn_jefe()
        
        # Verificar si el jefe fue derrotado
        if self.jefe and not self.jefe.esta_vivo and not self.jefe_derrotado:
            self.jefe_derrotado = True
            self.restaurar_musica_normal()
        
        # No spawnear más enemigos normales si el jefe está activo
        if self.jefe and self.jefe.esta_vivo:
            return
        
        # No spawnear enemigos normales durante oleadas
        if oleada_activa:
            return
        
        nuevo_enemigo = self.spawn_manager.actualizar(dt, self.enemigos, posicion_jugador_x)
        if nuevo_enemigo:
            self.agregar_enemigo(nuevo_enemigo)
    
    def spawn_jefe(self):
        """Crea el jefe del nivel al final."""
        if not self.jefe_spawneado:
            self.jefe = JefeNivel1(8500, 450)  # Posición al final del nivel corto
            self.jefe_spawneado = True
            print("¡¡¡ JEFE DEL NIVEL 1 HA APARECIDO !!!")
            
            # Reproducir música del jefe
            try:
                pygame.mixer.music.stop()
                pygame.mixer.music.load('/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/nivel1/Living Everyday - World Music - (Azyiisenne Ese).mp3')
                pygame.mixer.music.play(-1)  # Loop infinito
                pygame.mixer.music.set_volume(0.5)
                print("🎵 Música del jefe iniciada!")
            except Exception as e:
                print(f"Error al cargar música del jefe: {e}")
    
    def restaurar_musica_normal(self):
        """Restaura la música normal después de derrotar al jefe."""
        try:
            import random
            canciones = [
                '/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/Ametauna.mp3',
                '/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/El Aguilillo.mp3',
                '/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/El Carretero.mp3',
                '/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/Sombrero de sao.mp3',
                '/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/Viva Santa Cruz.mp3'
            ]
            cancion = random.choice(canciones)
            pygame.mixer.music.stop()
            pygame.mixer.music.load(cancion)
            pygame.mixer.music.play(-1)
            pygame.mixer.music.set_volume(0.4)
            print(f"🎵 ¡Jefe derrotado! Música normal restaurada: {cancion.split('/')[-1]}")
        except Exception as e:
            print(f"Error al restaurar música normal: {e}")
    
    def agregar_enemigo(self, enemigo):
        """
        Agrega un enemigo a la lista.
        
        Args:
            enemigo: Instancia de enemigo a agregar
        """
        self.enemigos.append(enemigo)
    
    def eliminar_enemigo(self, enemigo):
        """
        Elimina un enemigo de la lista.
        
        Args:
            enemigo: Instancia de enemigo a eliminar
        """
        if enemigo in self.enemigos:
            self.enemigos.remove(enemigo)
    
    def eliminar_enemigos_muertos(self):
        """Elimina todos los enemigos que han muerto."""
        self.enemigos = [e for e in self.enemigos if e.esta_vivo]
    
    def obtener_enemigos(self):
        """
        Obtiene la lista de enemigos.
        
        Returns:
            list: Lista de enemigos
        """
        return self.enemigos
    
    def contar_enemigos_vivos(self):
        """
        Cuenta los enemigos que están vivos.
        
        Returns:
            int: Cantidad de enemigos vivos
        """
        return len([e for e in self.enemigos if e.esta_vivo])
    
    def todos_derrotados(self):
        """
        Verifica si todos los enemigos han sido derrotados.
        
        Returns:
            bool: True si no quedan enemigos vivos
        """
        return self.contar_enemigos_vivos() == 0
