"""
Sistema de power-ups coleccionables.
Aparecen al derrotar enemigos y dan ventajas temporales o permanentes.
"""

import random
from pgzero.builtins import Actor
import pygame


class PowerUp:
    """
    Clase base para todos los power-ups del juego.
    """
    
    # Tipos de power-ups disponibles
    TIPOS = {
        'vida': {
            'imagen': 'power_ups/vida',
            'duracion': 0,  # Instantáneo
            'valor': 30,
            'descripcion': '+30 HP',
            'color': (0, 255, 0)
        },
        'mana': {
            'imagen': 'power_ups/mana',
            'duracion': 0,  # Instantáneo
            'valor': 20,
            'descripcion': '+20 HP',
            'color': (0, 100, 255)
        },
        'speed_boost': {
            'imagen': 'power_ups/speed',
            'duracion': 10.0,  # 10 segundos
            'valor': 1.5,  # Multiplicador
            'descripcion': 'Velocidad x1.5',
            'color': (255, 255, 0)
        },
        'escudo': {
            'imagen': 'power_ups/escudo',
            'duracion': 8.0,  # 8 segundos
            'valor': 1,
            'descripcion': 'Invencible 8s',
            'color': (100, 200, 255)
        },
        'dano_boost': {
            'imagen': 'power_ups/dano',
            'duracion': 15.0,  # 15 segundos
            'valor': 2.0,  # Multiplicador
            'descripcion': 'Daño x2',
            'color': (255, 50, 50)
        }
    }
    
    def __init__(self, tipo, x, y):
        """
        Inicializa un power-up.
        
        Args:
            tipo (str): Tipo de power-up ('vida', 'mana', 'speed_boost', 'escudo', 'dano_boost')
            x (float): Posición X
            y (float): Posición Y
        """
        self.tipo = tipo
        self.config = self.TIPOS[tipo]
        
        # Guardar color siempre
        self.color = self.config['color']
        
        # Actor visual
        try:
            self.actor = Actor(self.config['imagen'])
            self.actor.x = x
            self.actor.y = y
        except:
            # Fallback: crear un cuadrado de color
            self.actor = None
            self.x = x
            self.y = y
            self.size = 20
        
        # Propiedades
        self.duracion = self.config['duracion']
        self.valor = self.config['valor']
        self.descripcion = self.config['descripcion']
        self.activo = True
        self.recogido = False
        
        # Animación de flotación
        self.tiempo_flotacion = 0
        self.offset_y = 0
        self.velocidad_flotacion = 2.0
        self.amplitud_flotacion = 10
    
    def actualizar(self, dt):
        """
        Actualiza la animación del power-up.
        
        Args:
            dt (float): Delta time
        """
        if not self.activo or self.recogido:
            return
        
        # Animación de flotación
        self.tiempo_flotacion += dt * self.velocidad_flotacion
        self.offset_y = self.amplitud_flotacion * (0.5 + 0.5 * pygame.math.Vector2(0, 1).rotate(self.tiempo_flotacion * 180).y)
    
    def verificar_colision(self, jugador):
        """
        Verifica si el jugador recoge el power-up.
        
        Args:
            jugador: Personaje del jugador
            
        Returns:
            bool: True si fue recogido
        """
        if self.recogido or not self.activo:
            return False
        
        # Calcular distancia
        if self.actor:
            distancia = ((self.actor.x - jugador.actor.x) ** 2 + 
                        (self.actor.y - jugador.actor.y) ** 2) ** 0.5
        else:
            distancia = ((self.x - jugador.actor.x) ** 2 + 
                        (self.y - jugador.actor.y) ** 2) ** 0.5
        
        # Radio de colisión
        radio_colision = 40
        
        if distancia < radio_colision:
            self.recogido = True
            self.aplicar_efecto(jugador)
            return True
        
        return False
    
    def aplicar_efecto(self, jugador):
        """
        Aplica el efecto del power-up al jugador.
        
        Args:
            jugador: Personaje del jugador
        """
        # Silencioso - no mostrar mensajes para no entorpecer gameplay
        # print(f"💫 {self.descripcion} recogido!")
        
        if self.tipo == 'vida':
            # Usar vida_actual (sistema del juego)
            jugador.vida_actual = min(100, jugador.vida_actual + self.valor)
            # Sincronizar con energia
            jugador.energia = jugador.vida_actual
            
        elif self.tipo == 'mana':
            # El juego no tiene sistema de maná separado, restaurar vida también
            jugador.vida_actual = min(100, jugador.vida_actual + self.valor)
            jugador.energia = jugador.vida_actual
            
        elif self.tipo == 'speed_boost':
            if not hasattr(jugador, 'efectos_activos'):
                jugador.efectos_activos = {}
            jugador.efectos_activos['speed_boost'] = {
                'tiempo_restante': self.duracion,
                'valor': self.valor,
                'velocidad_original': jugador.velocidad
            }
            jugador.velocidad = jugador.efectos_activos['speed_boost']['velocidad_original'] * self.valor
            
        elif self.tipo == 'escudo':
            if not hasattr(jugador, 'efectos_activos'):
                jugador.efectos_activos = {}
            jugador.efectos_activos['escudo'] = {
                'tiempo_restante': self.duracion,
                'valor': self.valor
            }
            jugador.invencible = True
            
        elif self.tipo == 'dano_boost':
            if not hasattr(jugador, 'efectos_activos'):
                jugador.efectos_activos = {}
            jugador.efectos_activos['dano_boost'] = {
                'tiempo_restante': self.duracion,
                'valor': self.valor,
                'dano_original': jugador.dano
            }
            jugador.dano = int(jugador.efectos_activos['dano_boost']['dano_original'] * self.valor)
    
    def dibujar(self, screen, camera_x, camera_y):
        """
        Dibuja el power-up en pantalla.
        
        Args:
            screen: Superficie de Pygame Zero
            camera_x (float): Desplazamiento de cámara X
            camera_y (float): Desplazamiento de cámara Y
        """
        if self.recogido or not self.activo:
            return
        
        if self.actor:
            # Dibujar con actor
            pos_x = self.actor.x - camera_x
            pos_y = self.actor.y - camera_y + self.offset_y
            
            # Dibujar solo si está en pantalla
            if -50 < pos_x < screen.width + 50 and -50 < pos_y < screen.height + 50:
                # Glow effect (círculo brillante detrás)
                pygame.draw.circle(screen.surface, (*self.color, 100), 
                                 (int(pos_x), int(pos_y)), 25, 0)
                
                # Actor
                temp_y = self.actor.y
                self.actor.y += self.offset_y
                self.actor.draw()
                screen.blit(self.actor._surf, 
                          (pos_x - self.actor.width // 2, 
                           pos_y - self.actor.height // 2))
                self.actor.y = temp_y
        else:
            # Dibujar cuadrado simple
            pos_x = self.x - camera_x
            pos_y = self.y - camera_y + self.offset_y
            
            if -50 < pos_x < screen.width + 50 and -50 < pos_y < screen.height + 50:
                # Glow
                pygame.draw.circle(screen.surface, (*self.color, 100), 
                                 (int(pos_x), int(pos_y)), 20, 0)
                # Cuadrado
                pygame.draw.rect(screen.surface, self.color, 
                               (pos_x - self.size // 2, pos_y - self.size // 2, 
                                self.size, self.size), 0)


class GestorPowerUps:
    """
    Gestiona todos los power-ups del juego.
    """
    
    def __init__(self):
        """Inicializa el gestor de power-ups."""
        self.power_ups = []
        self.probabilidad_drop = 0.15  # 15% de probabilidad de drop
        
        # Probabilidades por tipo
        self.probabilidades_tipos = {
            'vida': 0.30,      # 30%
            'mana': 0.25,      # 25%
            'speed_boost': 0.20,  # 20%
            'escudo': 0.15,    # 15%
            'dano_boost': 0.10  # 10%
        }
    
    def spawn_power_up(self, x, y, tipo=None):
        """
        Crea un power-up en una posición.
        
        Args:
            x (float): Posición X
            y (float): Posición Y
            tipo (str, optional): Tipo específico, o aleatorio si es None
        """
        if tipo is None:
            # Elegir tipo aleatorio basado en probabilidades
            rand = random.random()
            acumulado = 0
            for t, prob in self.probabilidades_tipos.items():
                acumulado += prob
                if rand < acumulado:
                    tipo = t
                    break
        
        power_up = PowerUp(tipo, x, y)
        self.power_ups.append(power_up)
        print(f"✨ Power-up {tipo} spawneado en ({x}, {y})")
    
    def enemigo_derrotado(self, enemigo_x, enemigo_y):
        """
        Posibilidad de spawn al derrotar enemigo.
        
        Args:
            enemigo_x (float): Posición X del enemigo
            enemigo_y (float): Posición Y del enemigo
        """
        if random.random() < self.probabilidad_drop:
            self.spawn_power_up(enemigo_x, enemigo_y)
    
    def actualizar(self, dt, jugador):
        """
        Actualiza todos los power-ups.
        
        Args:
            dt (float): Delta time
            jugador: Personaje del jugador
        """
        # Actualizar power-ups
        for power_up in self.power_ups[:]:
            power_up.actualizar(dt)
            
            # Verificar colisión con jugador
            if power_up.verificar_colision(jugador):
                pass  # El efecto ya fue aplicado
        
        # Remover power-ups recogidos
        self.power_ups = [p for p in self.power_ups if not p.recogido]
        
        # Actualizar efectos temporales del jugador
        self.actualizar_efectos_jugador(dt, jugador)
    
    def actualizar_efectos_jugador(self, dt, jugador):
        """
        Actualiza los efectos temporales activos en el jugador.
        
        Args:
            dt (float): Delta time
            jugador: Personaje del jugador
        """
        if not hasattr(jugador, 'efectos_activos'):
            return
        
        efectos_terminados = []
        
        for efecto, datos in jugador.efectos_activos.items():
            datos['tiempo_restante'] -= dt
            
            if datos['tiempo_restante'] <= 0:
                efectos_terminados.append(efecto)
                
                # Restaurar valores originales (silencioso)
                if efecto == 'speed_boost':
                    jugador.velocidad = datos['velocidad_original']
                    # print("⏱️ Speed boost terminado")
                    
                elif efecto == 'escudo':
                    jugador.invencible = False
                    # print("⏱️ Escudo terminado")
                    
                elif efecto == 'dano_boost':
                    jugador.dano = datos['dano_original']
                    # print("⏱️ Daño boost terminado")
        
        # Remover efectos terminados
        for efecto in efectos_terminados:
            del jugador.efectos_activos[efecto]
    
    def dibujar(self, screen, camera_x, camera_y):
        """
        Dibuja todos los power-ups.
        
        Args:
            screen: Superficie de Pygame Zero
            camera_x (float): Desplazamiento de cámara X
            camera_y (float): Desplazamiento de cámara Y
        """
        for power_up in self.power_ups:
            power_up.dibujar(screen, camera_x, camera_y)
    
    def limpiar(self):
        """Limpia todos los power-ups."""
        self.power_ups.clear()
