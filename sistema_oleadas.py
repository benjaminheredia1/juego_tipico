"""
Sistema de oleadas de enemigos.
Spawn de enemigos por waves con dificultad creciente.
"""

import random
from personajes.enemigos import PapeleoAndante


class GestorOleadas:
    """
    Gestiona el sistema de oleadas de enemigos.
    """
    
    def __init__(self, nivel_ancho=9000):
        """
        Inicializa el gestor de oleadas.
        
        Args:
            nivel_ancho (int): Ancho del nivel
        """
        self.nivel_ancho = nivel_ancho
        
        # Estado de oleadas
        self.oleada_actual = 0
        self.oleadas_completadas = 0
        self.en_oleada = False
        self.oleada_completa = False
        
        # Configuración de oleadas (reducido para nivel corto)
        self.enemigos_por_oleada_base = 5
        self.incremento_por_oleada = 1
        self.max_oleadas = 3  # Solo 3 oleadas en el nivel corto
        
        # Control de spawn
        self.enemigos_oleada_actual = []
        self.enemigos_a_spawnear = 0
        self.enemigos_spawneados = 0
        self.tiempo_entre_spawns = 2.0  # Más lento para mejor balance
        self.tiempo_desde_spawn = 0
        
        # Zonas de spawn (dividir el nivel en secciones)
        self.zonas_oleadas = self._crear_zonas_oleadas()
        self.zona_actual = 0
        
        # Recompensas
        self.recompensa_pendiente = False
        self.tipo_recompensa = None
        
        # Tiempo entre oleadas
        self.tiempo_descanso = 5.0
        self.tiempo_descanso_actual = 0
        
    def _crear_zonas_oleadas(self):
        """
        Crea zonas para las oleadas a lo largo del nivel.
        Solo en áreas específicas, no en todo el mapa.
        
        Returns:
            list: Lista de zonas (x_inicio, x_fin)
        """
        zonas = []
        
        # Zonas específicas para oleadas (adaptadas al nivel corto)
        # Distribuir 3 oleadas en el nivel de 9000px
        posiciones_oleadas = [
            2500,   # Oleada 1
            5000,   # Oleada 2
            7500    # Oleada 3 (antes del jefe)
        ]
        
        for i, pos in enumerate(posiciones_oleadas):
            ancho_zona = 1000  # Zona de 1000px
            x_inicio = pos - ancho_zona // 2
            x_fin = pos + ancho_zona // 2
            x_centro = pos
            zonas.append({
                'x_inicio': x_inicio,
                'x_fin': x_fin,
                'x_centro': x_centro,
                'activada': False
            })
        
        return zonas
    
    def verificar_inicio_oleada(self, jugador_x):
        """
        Verifica si el jugador entra en una zona de oleada.
        
        Args:
            jugador_x (float): Posición X del jugador
            
        Returns:
            bool: True si se inicia una oleada
        """
        if self.en_oleada or self.oleada_completa:
            return False
        
        # Verificar si el jugador entra en una nueva zona
        for i, zona in enumerate(self.zonas_oleadas):
            if not zona['activada'] and zona['x_inicio'] <= jugador_x <= zona['x_fin']:
                zona['activada'] = True
                self.iniciar_oleada(i + 1, zona)
                return True
        
        return False
    
    def iniciar_oleada(self, numero_oleada, zona):
        """
        Inicia una nueva oleada.
        
        Args:
            numero_oleada (int): Número de la oleada
            zona (dict): Zona donde ocurre la oleada
        """
        self.oleada_actual = numero_oleada
        self.en_oleada = True
        self.oleada_completa = False
        self.zona_actual = zona
        
        # Calcular enemigos de esta oleada
        self.enemigos_a_spawnear = self.enemigos_por_oleada_base + (numero_oleada - 1) * self.incremento_por_oleada
        self.enemigos_spawneados = 0
        self.enemigos_oleada_actual.clear()
        self.tiempo_desde_spawn = 0
        
        print(f"🌊 ¡OLEADA {numero_oleada}/{self.max_oleadas}!")
        print(f"   Derrota {self.enemigos_a_spawnear} enemigos")
    
    def actualizar(self, dt, enemigos_lista, jugador_x):
        """
        Actualiza el sistema de oleadas.
        
        Args:
            dt (float): Delta time
            enemigos_lista (list): Lista de enemigos activos
            jugador_x (float): Posición X del jugador
        """
        # Verificar inicio de nueva oleada
        if not self.en_oleada and not self.oleada_completa:
            self.verificar_inicio_oleada(jugador_x)
        
        # Actualizar oleada activa
        if self.en_oleada:
            self._actualizar_oleada_activa(dt, enemigos_lista)
        
        # Tiempo de descanso entre oleadas
        if self.oleada_completa:
            self.tiempo_descanso_actual += dt
            if self.tiempo_descanso_actual >= self.tiempo_descanso:
                self.oleada_completa = False
                self.tiempo_descanso_actual = 0
    
    def _actualizar_oleada_activa(self, dt, enemigos_lista):
        """
        Actualiza la oleada activa.
        
        Args:
            dt (float): Delta time
            enemigos_lista (list): Lista de enemigos activos
        """
        # Spawn de enemigos
        if self.enemigos_spawneados < self.enemigos_a_spawnear:
            self.tiempo_desde_spawn += dt
            
            if self.tiempo_desde_spawn >= self.tiempo_entre_spawns:
                self._spawnear_enemigo_oleada(enemigos_lista)
                self.tiempo_desde_spawn = 0
        
        # Verificar si la oleada está completa
        else:
            # Contar enemigos vivos de esta oleada
            enemigos_vivos = sum(1 for e in self.enemigos_oleada_actual if e in enemigos_lista and e.esta_vivo)
            
            if enemigos_vivos == 0:
                self.completar_oleada()
    
    def _spawnear_enemigo_oleada(self, enemigos_lista):
        """
        Spawnea un enemigo para la oleada actual.
        
        Args:
            enemigos_lista (list): Lista de enemigos activos
        """
        zona = self.zona_actual
        
        # Posición aleatoria MÁS DISPERSA en la zona
        # Dividir zona en secciones para mejor distribución
        seccion_ancho = (zona['x_fin'] - zona['x_inicio']) / max(self.enemigos_a_spawnear, 5)
        seccion = self.enemigos_spawneados % max(int(seccion_ancho / 500), 1)
        
        x_min = int(zona['x_inicio'] + (seccion * seccion_ancho))
        x_max = int(min(x_min + seccion_ancho, zona['x_fin']))
        
        x = random.randint(x_min, x_max)
        y = 450  # Altura estándar
        
        # Velocidad variable (más lenta para mejor balance)
        velocidad = random.uniform(1.2, 2.2)
        
        # Crear enemigo
        enemigo = PapeleoAndante(x, y, velocidad)
        
        # Hacer más difíciles en oleadas avanzadas (pero no tanto)
        if self.oleada_actual > 5:
            enemigo.vida_maxima = int(enemigo.vida_maxima * (1 + (self.oleada_actual - 5) * 0.05))
            enemigo.vida = enemigo.vida_maxima
            enemigo.dano_ataque = int(enemigo.dano_ataque * (1 + (self.oleada_actual - 5) * 0.03))
        
        enemigos_lista.append(enemigo)
        self.enemigos_oleada_actual.append(enemigo)
        self.enemigos_spawneados += 1
    
    def completar_oleada(self):
        """Marca la oleada como completada."""
        self.en_oleada = False
        self.oleada_completa = True
        self.oleadas_completadas += 1
        
        # Determinar recompensa
        self.recompensa_pendiente = True
        self.tipo_recompensa = self._elegir_recompensa()
        
        print(f"✅ ¡OLEADA {self.oleada_actual} COMPLETADA!")
        print(f"   Recompensa: {self.tipo_recompensa}")
    
    def _elegir_recompensa(self):
        """
        Elige una recompensa aleatoria.
        
        Returns:
            str: Tipo de power-up como recompensa
        """
        # Oleadas tempranas: más vida/maná
        # Oleadas tardías: más power-ups de combate
        if self.oleada_actual <= 5:
            return random.choice(['vida', 'vida', 'mana', 'speed_boost'])
        elif self.oleada_actual <= 10:
            return random.choice(['vida', 'mana', 'speed_boost', 'dano_boost'])
        else:
            return random.choice(['speed_boost', 'dano_boost', 'escudo', 'escudo'])
    
    def obtener_recompensa(self):
        """
        Obtiene y consume la recompensa pendiente.
        
        Returns:
            str or None: Tipo de recompensa, o None si no hay
        """
        if self.recompensa_pendiente:
            self.recompensa_pendiente = False
            return self.tipo_recompensa
        return None
    
    def obtener_progreso(self):
        """
        Obtiene el progreso de oleadas.
        
        Returns:
            dict: Información de progreso
        """
        return {
            'oleada_actual': self.oleada_actual,
            'oleadas_completadas': self.oleadas_completadas,
            'max_oleadas': self.max_oleadas,
            'en_oleada': self.en_oleada,
            'enemigos_restantes': sum(1 for e in self.enemigos_oleada_actual if e.esta_vivo) if self.en_oleada else 0,
            'enemigos_totales': self.enemigos_a_spawnear if self.en_oleada else 0
        }
    
    def reiniciar(self):
        """Reinicia el sistema de oleadas."""
        self.oleada_actual = 0
        self.oleadas_completadas = 0
        self.en_oleada = False
        self.oleada_completa = False
        self.enemigos_oleada_actual.clear()
        self.recompensa_pendiente = False
        
        # Reiniciar zonas
        for zona in self.zonas_oleadas:
            zona['activada'] = False
    
    def dibujar_ui(self, screen):
        """
        Dibuja la UI de oleadas.
        
        Args:
            screen: Superficie de Pygame Zero
        """
        if not self.en_oleada:
            return
        
        # Texto de oleada
        texto_oleada = f"🌊 OLEADA {self.oleada_actual}/{self.max_oleadas}"
        screen.draw.text(texto_oleada, 
                        (screen.width // 2 - 100, 30),
                        color='white', 
                        fontsize=32,
                        shadow=(2, 2),
                        scolor='black')
        
        # Contador de enemigos
        enemigos_vivos = sum(1 for e in self.enemigos_oleada_actual if e.esta_vivo)
        texto_enemigos = f"Enemigos: {enemigos_vivos}/{self.enemigos_a_spawnear}"
        screen.draw.text(texto_enemigos,
                        (screen.width // 2 - 80, 65),
                        color='yellow',
                        fontsize=24,
                        shadow=(1, 1),
                        scolor='black')
