"""
Jefe del Nivel 2 - La Torre
"""

from personajes.base import Personaje
import random
import pygame


class JefeNivel2(Personaje):
    """
    Jefe final del Nivel 2.
    Boss en la azotea con ataques aéreos y de área.
    """
    
    def __init__(self, x, y):
        """
        Inicializa el jefe del nivel 2.
        
        Args:
            x (float): Posición X inicial
            y (float): Posición Y inicial
        """
        super().__init__('papeleo_andante/papeleo_andante_11.png', x, y, velocidad=3)
        
        # Características del jefe
        self.nombre = "El Gran Burócrata"
        self.es_jefe = True
        self.vida_maxima = 800  # Más fuerte que Jefe Nivel 1
        self.vida = 800
        self.energia = 800
        self.vida_actual = 800
        self.dano = 35
        self.defensa = 10
        
        # Visual - Más grande
        self.actor.scale = 2.0
        
        # Estados del jefe
        self.estado = 'apareciendo'
        self.tiempo_estado = 0
        self.estados_disponibles = ['idle', 'persiguiendo', 'ataque_salto', 'ataque_area', 'ataque_lluvia']
        
        # Detección y ataque
        self.rango_deteccion = 1000
        self.rango_ataque = 150
        
        # Cooldowns
        self.cooldown_ataque = 2.0
        self.tiempo_desde_ataque = 0
        self.cooldown_habilidad = 5.0
        self.tiempo_desde_habilidad = 0
        
        # Ataques especiales
        self.en_salto = False
        self.salto_y_inicial = y
        self.salto_altura_max = 300
        self.salto_velocidad = 8
        
        # Ataque de área
        self.area_activa = False
        self.area_radio = 300
        self.area_tiempo = 0
        self.area_duracion = 2.0
        
        # Lluvia de proyectiles
        self.proyectiles_lluvia = []
        
        # Invulnerabilidad durante aparición
        self.invulnerable = True
        
        print(f"👑 {self.nombre} ha aparecido! (Vida: {self.vida_maxima})")
    
    def actualizar(self, dt, jugador, nivel_ancho, nivel_alto):
        """
        Actualiza el jefe.
        
        Args:
            dt (float): Delta time
            jugador: Personaje del jugador
            nivel_ancho (int): Ancho del nivel
            nivel_alto (int): Alto del nivel
        """
        self.tiempo_estado += dt
        self.tiempo_desde_ataque += dt
        self.tiempo_desde_habilidad += dt
        
        # Actualizar según estado
        if self.estado == 'apareciendo':
            if self.tiempo_estado > 2.0:
                self.estado = 'idle'
                self.tiempo_estado = 0
                self.invulnerable = False
                print("👑 ¡El jefe está listo para pelear!")
        
        elif self.estado == 'idle':
            if self.tiempo_estado > 1.0:
                # Decidir siguiente estado
                if self.detectar_jugador(jugador):
                    self.estado = 'persiguiendo'
                    self.tiempo_estado = 0
        
        elif self.estado == 'persiguiendo':
            self.perseguir_jugador(jugador, dt, nivel_ancho, nivel_alto)
            
            # Elegir ataque
            if self.esta_en_rango_ataque(jugador) and self.tiempo_desde_ataque >= self.cooldown_ataque:
                self.elegir_ataque(jugador)
            
            # Usar habilidad especial
            elif self.tiempo_desde_habilidad >= self.cooldown_habilidad:
                self.usar_habilidad_especial(jugador)
        
        elif self.estado == 'ataque_salto':
            self.actualizar_ataque_salto(dt, jugador)
        
        elif self.estado == 'ataque_area':
            self.actualizar_ataque_area(dt, jugador)
        
        elif self.estado == 'ataque_lluvia':
            self.actualizar_ataque_lluvia(dt, jugador)
        
        # Actualizar proyectiles
        self.actualizar_proyectiles(dt)
        
        # Actualizar cooldown de ataque
        self.actualizar_cooldown_ataque(dt)
    
    def detectar_jugador(self, jugador):
        """
        Detecta si el jugador está en rango.
        
        Args:
            jugador: Personaje del jugador
            
        Returns:
            bool: True si detecta al jugador
        """
        distancia = abs(self.actor.x - jugador.actor.x) + abs(self.actor.y - jugador.actor.y)
        return distancia <= self.rango_deteccion
    
    def esta_en_rango_ataque(self, jugador):
        """
        Verifica si el jugador está en rango de ataque.
        
        Args:
            jugador: Personaje del jugador
            
        Returns:
            bool: True si está en rango
        """
        distancia = ((self.actor.x - jugador.actor.x)**2 + 
                    (self.actor.y - jugador.actor.y)**2)**0.5
        return distancia <= self.rango_ataque
    
    def perseguir_jugador(self, jugador, dt, nivel_ancho, nivel_alto):
        """
        Persigue al jugador.
        
        Args:
            jugador: Personaje del jugador
            dt (float): Delta time
            nivel_ancho (int): Ancho del nivel
            nivel_alto (int): Alto del nivel
        """
        # Moverse hacia el jugador
        if self.actor.x < jugador.actor.x:
            self.mover(self.velocidad, 0, nivel_ancho, nivel_alto)
        elif self.actor.x > jugador.actor.x:
            self.mover(-self.velocidad, 0, nivel_ancho, nivel_alto)
        
        # Moverse verticalmente
        if abs(self.actor.y - jugador.actor.y) > 50:
            if self.actor.y < jugador.actor.y:
                self.mover(0, self.velocidad * 0.5, nivel_ancho, nivel_alto)
            else:
                self.mover(0, -self.velocidad * 0.5, nivel_ancho, nivel_alto)
    
    def perseguir_jugador_con_colisiones(self, jugador, nivel_ancho, nivel_alto, colisiones=None):
        """
        Persigue al jugador (versión con colisiones para compatibilidad con sistema de combate).
        
        Args:
            jugador: Personaje del jugador
            nivel_ancho (int): Ancho del nivel
            nivel_alto (int): Alto del nivel
            colisiones (list): Lista de objetos con los que verificar colisión (ignorado por jefe)
        """
        # Moverse hacia el jugador
        if self.actor.x < jugador.actor.x:
            self.mover(self.velocidad, 0, nivel_ancho, nivel_alto)
        elif self.actor.x > jugador.actor.x:
            self.mover(-self.velocidad, 0, nivel_ancho, nivel_alto)
        
        # Moverse verticalmente
        if abs(self.actor.y - jugador.actor.y) > 50:
            if self.actor.y < jugador.actor.y:
                self.mover(0, self.velocidad * 0.5, nivel_ancho, nivel_alto)
            else:
                self.mover(0, -self.velocidad * 0.5, nivel_ancho, nivel_alto)
    
    def elegir_ataque(self, jugador):
        """
        Elige un ataque aleatorio.
        
        Args:
            jugador: Personaje del jugador
        """
        ataques = ['basico', 'area', 'salto']
        ataque = random.choice(ataques)
        
        if ataque == 'basico':
            self.atacar_jugador(jugador)
        elif ataque == 'area':
            self.iniciar_ataque_area()
        elif ataque == 'salto':
            self.iniciar_ataque_salto()
        
        self.tiempo_desde_ataque = 0
    
    def usar_habilidad_especial(self, jugador):
        """
        Usa una habilidad especial.
        
        Args:
            jugador: Personaje del jugador
        """
        # Fase del jefe determina habilidades
        porcentaje_vida = self.vida / self.vida_maxima
        
        if porcentaje_vida > 0.5:
            # Fase 1: Lluvia ocasional
            if random.random() < 0.3:
                self.iniciar_lluvia_proyectiles()
        else:
            # Fase 2: Lluvia más frecuente
            self.iniciar_lluvia_proyectiles()
        
        self.tiempo_desde_habilidad = 0
    
    def atacar_jugador(self, jugador):
        """
        Ataque básico cuerpo a cuerpo.
        
        Args:
            jugador: Personaje del jugador
            
        Returns:
            bool: True si golpeó al jugador
        """
        if self.aturdido or not jugador.esta_vivo:
            return False
        
        if self.esta_en_rango_ataque(jugador):
            jugador.recibir_dano(self.dano, self)
            return True
        return False
    
    def iniciar_ataque_salto(self):
        """Inicia el ataque de salto."""
        self.estado = 'ataque_salto'
        self.tiempo_estado = 0
        self.en_salto = True
        self.salto_y_inicial = self.actor.y
        print("👑 ¡Ataque de Salto!")
    
    def actualizar_ataque_salto(self, dt, jugador):
        """
        Actualiza el ataque de salto.
        
        Args:
            dt (float): Delta time
            jugador: Personaje del jugador
        """
        if self.tiempo_estado < 0.5:
            # Subir
            self.actor.y -= self.salto_velocidad
        elif self.tiempo_estado < 1.0:
            # Bajar rápido
            self.actor.y += self.salto_velocidad * 2
            
            # Verificar impacto
            if abs(self.actor.y - jugador.actor.y) < 100 and abs(self.actor.x - jugador.actor.x) < 150:
                jugador.recibir_dano(self.dano * 1.5, self)
        else:
            # Aterrizar
            if self.actor.y >= self.salto_y_inicial:
                self.actor.y = self.salto_y_inicial
                self.en_salto = False
                self.estado = 'idle'
                self.tiempo_estado = 0
    
    def iniciar_ataque_area(self):
        """Inicia el ataque de área."""
        self.estado = 'ataque_area'
        self.tiempo_estado = 0
        self.area_activa = True
        self.area_tiempo = 0
        print("👑 ¡Ataque de Área!")
    
    def actualizar_ataque_area(self, dt, jugador):
        """
        Actualiza el ataque de área.
        
        Args:
            dt (float): Delta time
            jugador: Personaje del jugador
        """
        self.area_tiempo += dt
        
        # Daño continuo en el área
        distancia = ((self.actor.x - jugador.actor.x)**2 + 
                    (self.actor.y - jugador.actor.y)**2)**0.5
        
        if distancia < self.area_radio and self.area_tiempo % 0.5 < dt:
            jugador.recibir_dano(self.dano * 0.5, self)
        
        # Terminar ataque
        if self.area_tiempo >= self.area_duracion:
            self.area_activa = False
            self.estado = 'idle'
            self.tiempo_estado = 0
    
    def iniciar_lluvia_proyectiles(self):
        """Inicia la lluvia de proyectiles."""
        self.estado = 'ataque_lluvia'
        self.tiempo_estado = 0
        self.proyectiles_lluvia.clear()
        
        # Crear múltiples proyectiles
        for i in range(10):
            proyectil = {
                'x': self.actor.x + random.randint(-400, 400),
                'y': self.actor.y - 500,
                'vy': 5,
                'dano': self.dano * 0.7,
                'activo': True
            }
            self.proyectiles_lluvia.append(proyectil)
        
        print("👑 ¡Lluvia de Papeles!")
    
    def actualizar_ataque_lluvia(self, dt, jugador):
        """
        Actualiza la lluvia de proyectiles.
        
        Args:
            dt (float): Delta time
            jugador: Personaje del jugador
        """
        if self.tiempo_estado > 3.0:
            self.estado = 'idle'
            self.tiempo_estado = 0
    
    def actualizar_proyectiles(self, dt):
        """
        Actualiza todos los proyectiles.
        
        Args:
            dt (float): Delta time
        """
        for proyectil in self.proyectiles_lluvia[:]:
            if proyectil['activo']:
                proyectil['y'] += proyectil['vy']
                
                # Remover si sale del mapa
                if proyectil['y'] > self.actor.y + 1000:
                    proyectil['activo'] = False
                    self.proyectiles_lluvia.remove(proyectil)
    
    def verificar_colision_proyectiles(self, jugador):
        """
        Verifica si algún proyectil golpea al jugador.
        
        Args:
            jugador: Personaje del jugador
            
        Returns:
            bool: True si hay colisión
        """
        for proyectil in self.proyectiles_lluvia[:]:
            if proyectil['activo']:
                distancia = ((proyectil['x'] - jugador.actor.x)**2 + 
                           (proyectil['y'] - jugador.actor.y)**2)**0.5
                
                if distancia < 50:
                    jugador.recibir_dano(proyectil['dano'], self)
                    proyectil['activo'] = False
                    self.proyectiles_lluvia.remove(proyectil)
                    return True
        return False
    
    def dibujar_proyectiles(self, screen, camera_x, camera_y):
        """
        Dibuja los proyectiles del jefe.
        
        Args:
            screen: Superficie de Pygame
            camera_x (float): Desplazamiento de cámara X
            camera_y (float): Desplazamiento de cámara Y
        """
        for proyectil in self.proyectiles_lluvia:
            if proyectil['activo']:
                pos_x = proyectil['x'] - camera_x
                pos_y = proyectil['y'] - camera_y
                
                if -50 < pos_x < screen.width + 50 and -50 < pos_y < screen.height + 50:
                    pygame.draw.circle(screen.surface, (200, 200, 50),
                                     (int(pos_x), int(pos_y)), 15)
        
        # Dibujar área de ataque si está activa
        if self.area_activa:
            pos_x = self.actor.x - camera_x
            pos_y = self.actor.y - camera_y
            
            # Círculo semi-transparente
            s = pygame.Surface((self.area_radio * 2, self.area_radio * 2), pygame.SRCALPHA)
            pygame.draw.circle(s, (255, 50, 50, 100), (self.area_radio, self.area_radio), self.area_radio)
            screen.surface.blit(s, (int(pos_x - self.area_radio), int(pos_y - self.area_radio)))
    
    def actualizar_cooldown_ataque(self, dt):
        """Actualiza el cooldown de ataque (compatibilidad)."""
        pass
