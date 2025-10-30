"""
Módulo para gestionar el spawn (aparición) de enemigos.
"""

import random
from personajes import PapeleoAndante


class SpawnManager:
    """
    Clase que maneja la generación de enemigos de forma continua.
    """
    
    def __init__(self, nivel_ancho=9000):
        """
        Inicializa el gestor de spawn.
        
        Args:
            nivel_ancho (int): Ancho del nivel para determinar zonas de spawn
        """
        self.nivel_ancho = nivel_ancho
        
        # Configuración de spawn - Moderado para nivel corto
        self.tiempo_entre_spawns = 5.0  # Segundos entre spawns (cada 5 segundos)
        self.tiempo_desde_ultimo_spawn = 0
        
        # Zona de spawn (lejos del jugador inicial) - escalada para el nivel más corto
        self.zona_spawn_min = 1000  # Mínimo X para spawn
        self.zona_spawn_max = nivel_ancho - 1000  # Máximo X para spawn
        
        # Límite de enemigos simultáneos - Menos enemigos para nivel corto
        self.max_enemigos = 20  # 20 enemigos simultáneos
        
    def actualizar(self, dt, enemigos, posicion_jugador_x):
        """
        Actualiza el sistema de spawn y genera nuevos enemigos.
        
        Args:
            dt (float): Delta time
            enemigos (list): Lista actual de enemigos
            posicion_jugador_x (float): Posición X del jugador
            
        Returns:
            PapeleoAndante o None: Nuevo enemigo si se generó uno
        """
        self.tiempo_desde_ultimo_spawn += dt
        
        # Verificar si es momento de generar un nuevo enemigo
        if self.tiempo_desde_ultimo_spawn >= self.tiempo_entre_spawns:
            # Contar enemigos vivos (esta_vivo es propiedad, no método)
            enemigos_vivos = len([e for e in enemigos if e.esta_vivo])
            
            # Solo spawnear si no alcanzamos el límite
            if enemigos_vivos < self.max_enemigos:
                self.tiempo_desde_ultimo_spawn = 0
                return self._crear_enemigo(posicion_jugador_x)
        
        return None
    
    def _crear_enemigo(self, posicion_jugador_x):
        """
        Crea un nuevo enemigo en una posición aleatoria.
        
        Args:
            posicion_jugador_x (float): Posición X del jugador
            
        Returns:
            PapeleoAndante: Nuevo enemigo
        """
        # Generar posición aleatoria, evitando spawns cerca del jugador
        while True:
            spawn_x = random.randint(self.zona_spawn_min, self.zona_spawn_max)
            
            # Asegurarse de que no spawne muy cerca del jugador (al menos 3000 píxeles en el nivel grande)
            if abs(spawn_x - posicion_jugador_x) > 3000:
                break
        
        spawn_y = 450  # Misma altura que el jugador
        
        # Variar un poco la velocidad para más variedad
        velocidad = random.uniform(1.5, 2.5)
        
        return PapeleoAndante(spawn_x, spawn_y, velocidad=velocidad)
  