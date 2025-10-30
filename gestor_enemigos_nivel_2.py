"""
Gestor de enemigos específico para el Nivel 2.
"""

from personajes import EnemigoVolador, EnemigoDistancia, EnemigoTanque, EnemigoRapido, Engrapadora, JefeNivel2
import random


class GestorEnemigosNivel2:
    """
    Gestiona enemigos específicos del Nivel 2.
    """
    
    def __init__(self):
        """Inicializa el gestor."""
        self.enemigos = []
        self.jefe = None
        self.jefe_spawneado = False
        self.jefe_derrotado = False
        
        # Configuración de spawns por piso - enemigos posicionados EN EL SUELO de cada piso
        # Jugador empieza en Y=20200 (sótano)
        # Los separadores (pisos) están en: 20650, 20310, 17500, 14000, 10500, 7000, 3500
        self.spawns_por_piso = {
            'sotano': {'y_min': 20200, 'y_max': 20250, 'cantidad': 5},  # Mismo nivel que el jugador
            'planta_baja': {'y_min': 17450, 'y_max': 17490, 'cantidad': 8},  # Cerca del piso en 17500
            'piso_1': {'y_min': 13950, 'y_max': 13990, 'cantidad': 7},  # Cerca del piso en 14000
            'piso_2': {'y_min': 10450, 'y_max': 10490, 'cantidad': 6},  # Cerca del piso en 10500
            'piso_3': {'y_min': 6950, 'y_max': 6990, 'cantidad': 5},  # Cerca del piso en 7000
            'azotea': {'y_min': 3450, 'y_max': 3490, 'cantidad': 0}  # Cerca del piso en 3500
        }
    
    def crear_enemigos_nivel_2(self, nivel_ancho):
        """
        Crea los enemigos iniciales del Nivel 2.
        
        Args:
            nivel_ancho (int): Ancho del nivel
        """
        self.enemigos.clear()
        
        enemigos_por_piso = {}  # Para debug
        
        for piso_nombre, config in self.spawns_por_piso.items():
            if config['cantidad'] == 0:
                continue
            
            enemigos_por_piso[piso_nombre] = []
            
            for i in range(config['cantidad']):
                x = random.randint(2000, nivel_ancho - 2000)
                y = random.randint(config['y_min'], config['y_max'])
                
                # Mezcla de tipos de enemigos, MENOS engrapadoras (son más raras)
                tipo = random.choice(['volador', 'distancia', 'rapido', 'tanque', 'rapido', 'distancia'])
                
                if tipo == 'volador':
                    # Voladores spawean solo un POCO arriba (50px)
                    enemigo = EnemigoVolador(x, y - 50)
                elif tipo == 'distancia':
                    enemigo = EnemigoDistancia(x, y)
                elif tipo == 'rapido':
                    enemigo = EnemigoRapido(x, y)
                else:
                    enemigo = EnemigoTanque(x, y)
                
                self.enemigos.append(enemigo)
                enemigos_por_piso[piso_nombre].append(f"({x}, {y})")
        
        # Agregar algunas engrapadoras específicamente (1 por cada 2 pisos)
        pisos_con_engrapadoras = ['sotano', 'piso_1', 'piso_3']
        for piso_nombre in pisos_con_engrapadoras:
            if piso_nombre in self.spawns_por_piso:
                config = self.spawns_por_piso[piso_nombre]
                x = random.randint(2000, nivel_ancho - 2000)
                y = random.randint(config['y_min'], config['y_max'])
                # Engrapadoras solo 80px arriba para que sean visibles
                enemigo = Engrapadora(x, y - 80)
                self.enemigos.append(enemigo)
                print(f"🦅 Engrapadora spawneada en {piso_nombre} (Y={y - 80})")
        
        print(f"✨ {len(self.enemigos)} enemigos creados en el Nivel 2")
        for piso, posiciones in enemigos_por_piso.items():
            print(f"   {piso}: {len(posiciones)} enemigos - Y range: {self.spawns_por_piso[piso]['y_min']}-{self.spawns_por_piso[piso]['y_max']}")
    
    def actualizar_spawn(self, dt, posicion_jugador_y):
        """
        Actualiza spawns (en Nivel 2 principalmente verifica jefe).
        
        Args:
            dt (float): Delta time
            posicion_jugador_y (float): Posición Y del jugador
        """
        # Spawnear jefe si llega a la azotea (ajustado a nuevo rango)
        if not self.jefe_spawneado and posicion_jugador_y <= 2000:
            self.spawn_jefe()
        
        # Verificar si el jefe fue derrotado
        if self.jefe and not self.jefe.esta_vivo and not self.jefe_derrotado:
            self.jefe_derrotado = True
            print("🎉 ¡JEFE DEL NIVEL 2 DERROTADO!")
    
    def spawn_jefe(self):
        """Crea el jefe del nivel 2."""
        if not self.jefe_spawneado:
            self.jefe = JefeNivel2(15000, 3000)  # Centro de la azotea
            self.jefe_spawneado = True
            print("¡¡¡ JEFE DEL NIVEL 2 HA APARECIDO !!!")
            
            # Aquí podrías cargar música específica del jefe
            try:
                import pygame
                pygame.mixer.music.stop()
                pygame.mixer.music.load('/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/nivel1/Living Everyday - World Music - (Azyiisenne Ese).mp3')
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(0.5)
            except Exception as e:
                print(f"⚠️ Error al cargar música del jefe: {e}")
    
    def agregar_enemigo(self, enemigo):
        """Agrega un enemigo a la lista."""
        self.enemigos.append(enemigo)
    
    def eliminar_enemigo(self, enemigo):
        """Elimina un enemigo de la lista."""
        if enemigo in self.enemigos:
            self.enemigos.remove(enemigo)
    
    def obtener_enemigos(self):
        """Retorna la lista de enemigos."""
        return self.enemigos
    
    def contar_enemigos_vivos(self):
        """Cuenta los enemigos vivos."""
        return len([e for e in self.enemigos if e.esta_vivo])
    
    def limpiar(self):
        """Limpia todos los enemigos."""
        self.enemigos.clear()
        self.jefe = None
        self.jefe_spawneado = False
        self.jefe_derrotado = False
