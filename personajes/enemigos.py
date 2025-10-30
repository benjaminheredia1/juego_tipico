"""
Módulo para todos los enemigos del juego.
"""

from .base import Personaje
import random
import pygame


class Enemigo(Personaje):
    """
    Clase base para todos los enemigos del juego.
    """
    
    def __init__(self, imagen_inicial, x, y, velocidad=3):
        """
        Inicializa un enemigo.
        
        Args:
            imagen_inicial (str): Ruta de la imagen inicial
            x (int): Posición inicial en X
            y (int): Posición inicial en Y
            velocidad (int): Velocidad de movimiento
        """
        super().__init__(imagen_inicial, x, y, velocidad)
        
        # Características específicas de enemigos
        self.tipo = "enemigo"
        self.agresivo = True
        self.rango_deteccion = 200
        self.rango_ataque = 20  # Reducido de 30 a 20
        self.dano_ataque = 10
        self.defensa = 0  # Defensa del enemigo
        
        # Sistema de ataque
        self.puede_atacar = True
        self.cooldown_ataque = 2.5  # Segundos entre ataques (aumentado significativamente)
        self.tiempo_desde_ataque = 0
        
        # Animación de daño predeterminada (frames 30, 31, 33 del papeleo andante)
        # No existe el frame 32, así que usamos 30, 31, 33
        self.animacion_dano = [
            'papeleo_andante/papeleo_andante_30.png',
            'papeleo_andante/papeleo_andante_31.png',
            'papeleo_andante/papeleo_andante_33.png'
        ]
        
        # Cargar sonido de golpe (compartido entre todos los enemigos)
        if not hasattr(Enemigo, 'sonido_golpe'):
            try:
                Enemigo.sonido_golpe = pygame.mixer.Sound('/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/golpe.mp3')
                Enemigo.sonido_golpe.set_volume(0.5)
            except Exception as e:
                print(f"Error al cargar sonido de golpe del enemigo: {e}")
                Enemigo.sonido_golpe = None
    
    def detectar_jugador(self, jugador):
        """
        Detecta si el jugador está dentro del rango.
        
        Args:
            jugador (Personaje): El personaje jugador
            
        Returns:
            bool: True si detecta al jugador
        """
        distancia = abs(self.actor.x - jugador.actor.x)
        return distancia <= self.rango_deteccion
    
    def esta_en_rango_ataque(self, jugador):
        """
        Verifica si el jugador está en rango de ataque.
        
        Args:
            jugador (Personaje): El personaje jugador
            
        Returns:
            bool: True si está en rango de ataque
        """
        distancia_x = abs(self.actor.x - jugador.actor.x)
        distancia_y = abs(self.actor.y - jugador.actor.y)
        # Debe estar cerca en X Y también en Y (no puede atacar a través de pisos)
        return distancia_x <= self.rango_ataque and distancia_y <= 80  # Reducido de 100 a 80
    
    def actualizar_cooldown_ataque(self, dt):
        """
        Actualiza el cooldown del ataque.
        
        Args:
            dt (float): Delta time
        """
        if not self.puede_atacar:
            self.tiempo_desde_ataque += dt
            if self.tiempo_desde_ataque >= self.cooldown_ataque:
                self.puede_atacar = True
                self.tiempo_desde_ataque = 0
    
    def atacar_jugador(self, jugador):
        """
        Ataca al jugador si está en rango.
        
        Args:
            jugador (Personaje): El personaje a atacar
            
        Returns:
            bool: True si realizó el ataque
        """
        # No puede atacar si está aturdido
        if self.aturdido:
            return False
            
        if self.esta_en_rango_ataque(jugador) and self.puede_atacar and jugador.esta_vivo:
            # Calcular daño y aplicarlo
            dano = self.dano_ataque
            jugador.recibir_dano(dano, jugador.defensa, origen_x=self.actor.x)
            self.puede_atacar = False
            
            # Reproducir sonido de golpe
            if hasattr(Enemigo, 'sonido_golpe') and Enemigo.sonido_golpe:
                Enemigo.sonido_golpe.play()
            
            return True
        return False
    
    def perseguir_jugador(self, jugador, nivel_ancho=54000, nivel_alto=18000):
        """
        Mueve el enemigo hacia el jugador.
        
        Args:
            jugador (Personaje): El personaje a perseguir
            nivel_ancho (int): Ancho del nivel
            nivel_alto (int): Alto del nivel
        """
        if not self.detectar_jugador(jugador):
            return
        
        # Si está en rango de ataque, no moverse más
        if self.esta_en_rango_ataque(jugador):
            return
        
        dx = 0
        
        # Moverse solo horizontalmente hacia el jugador
        if self.actor.x < jugador.actor.x:
            dx = self.velocidad
        elif self.actor.x > jugador.actor.x:
            dx = -self.velocidad
        
        if dx != 0:
            self.mover(dx, 0, nivel_ancho, nivel_alto)
            self.actualizar_animacion(0.016)  # Aproximadamente 60 FPS
    
    def perseguir_jugador_con_colisiones(self, jugador, nivel_ancho, nivel_alto, colisiones):
        """
        Mueve el enemigo hacia el jugador evitando colisiones.
        
        Args:
            jugador (Personaje): El personaje a perseguir
            nivel_ancho (int): Ancho del nivel
            nivel_alto (int): Alto del nivel
            colisiones (list): Lista de objetos con los que no debe colisionar
        """
        # No moverse si está aturdido
        if self.aturdido:
            return
            
        if not self.detectar_jugador(jugador):
            return
        
        # Si está en rango de ataque, no moverse más
        if self.esta_en_rango_ataque(jugador):
            return
        
        dx = 0
        
        # Moverse solo horizontalmente hacia el jugador
        if self.actor.x < jugador.actor.x:
            dx = self.velocidad
        elif self.actor.x > jugador.actor.x:
            dx = -self.velocidad
        
        if dx != 0:
            # Los enemigos no retroceden al colisionar, solo se detienen
            self.mover(dx, 0, nivel_ancho, nivel_alto, colisiones, retroceso_colision=False)
            self.actualizar_animacion(0.016)  # Aproximadamente 60 FPS


class PapeleoAndante(Enemigo):
    """
    Clase para el enemigo Papeleo Andante.
    """
    
    def __init__(self, x, y, velocidad=2):
        """
        Inicializa un Papeleo Andante.
        
        Args:
            x (int): Posición inicial en X
            y (int): Posición inicial en Y
            velocidad (int): Velocidad de movimiento
        """
        super().__init__('papeleo_andante/papeleo_andante_11.png', x, y, velocidad)
        
        # Definir animaciones de correr
        self.animacion_correr = [
            'papeleo_andante/papeleo_andante_01.png',
            'papeleo_andante/papeleo_andante_02.png',
            'papeleo_andante/papeleo_andante_03.png',
            'papeleo_andante/papeleo_andante_04.png',
            'papeleo_andante/papeleo_andante_05.png',
            'papeleo_andante/papeleo_andante_06.png',
            'papeleo_andante/papeleo_andante_07.png',
            'papeleo_andante/papeleo_andante_08.png',
            'papeleo_andante/papeleo_andante_09.png',
            'papeleo_andante/papeleo_andante_10.png',
            'papeleo_andante/papeleo_andante_11.png',
            'papeleo_andante/papeleo_andante_12.png'
        ]
        
        # Animación de ataque
        self.animacion_atacar = [
            'papeleo_andante/papeleo_andante_11.png',
            'papeleo_andante/papeleo_andante_12.png',
            'papeleo_andante/papeleo_andante_11.png'
        ]
        
        # Animación de daño (frames 30, 31, 33 - no existe el 32)
        self.animacion_dano = [
            'papeleo_andante/papeleo_andante_30.png',
            'papeleo_andante/papeleo_andante_31.png',
            'papeleo_andante/papeleo_andante_33.png'
        ]
        
        # Características específicas
        self.nombre = "Papeleo Andante"
        self.energia = 30  # Reducido de 50 a 30 para que mueran más rápido
        self.vida_actual = 30  # Sincronizar vida
        self.dano_ataque = 15  # Aumentado para ser más peligroso
        self.rango_deteccion = 400
        self.rango_ataque = 60  # Reducido de 90 a 60
        self.cooldown_ataque = 2.0  # Aumentado de 0.8 a 2.0 segundos
        self.velocidad = 2
        
        # Los enemigos no tienen invulnerabilidad
        self.duracion_invulnerabilidad = 0  # Sin invulnerabilidad para enemigos


class MiniBoss(Enemigo):
    """
    Mini-boss que aparece en checkpoints.
    Más fuerte que enemigos normales pero más débil que el jefe final.
    """
    
    def __init__(self, x, y, numero_checkpoint=1):
        """
        Inicializa un mini-boss.
        
        Args:
            x (int): Posición inicial en X
            y (int): Posición inicial en Y
            numero_checkpoint (int): Número del checkpoint (1-5)
        """
        # Usar sprites del papeleo andante por ahora
        super().__init__('papeleo_andante/papeleo_andante_11.png', x, y, velocidad=1.5)
        
        # Características mejoradas
        self.nombre = f"Guardián del Checkpoint {numero_checkpoint}"
        self.es_mini_boss = True
        self.numero_checkpoint = numero_checkpoint
        
        # Stats escalados por checkpoint
        base_vida = 150
        self.vida_maxima = base_vida + (numero_checkpoint * 50)
        self.vida = self.vida_maxima
        self.energia = self.vida_maxima
        self.vida_actual = self.vida_maxima
        
        base_dano = 25
        self.dano_ataque = base_dano + (numero_checkpoint * 5)
        
        self.defensa = 5 + numero_checkpoint
        
        # Comportamiento más agresivo
        self.rango_deteccion = 600
        self.rango_ataque = 70  # Reducido de 100 a 70
        self.cooldown_ataque = 1.5
        self.velocidad = 2.0
        
        # Visual distintivo (más grande)
        self.actor.scale = 1.5
        
        # No puede ser empujado tanto como enemigos normales
        self.fuerza_retroceso = 1
        
        print(f"👿 Mini-Boss spawneado: {self.nombre} (Vida: {self.vida_maxima}, Daño: {self.dano_ataque})")


class EnemigoRapido(Enemigo):
    """
    Enemigo rápido y ágil, hace menos daño pero es difícil de golpear.
    """
    
    def __init__(self, x, y):
        """Inicializa un enemigo rápido."""
        super().__init__('papeleo_andante/papeleo_andante_11.png', x, y, velocidad=4.0)
        
        self.nombre = "Corredor Veloz"
        self.vida_maxima = 20  # Reducido de 30
        self.vida = 20
        self.energia = 20
        self.vida_actual = 20
        
        self.dano_ataque = 10
        self.rango_deteccion = 500
        self.rango_ataque = 50  # Reducido de 70 a 50
        self.cooldown_ataque = 1.0
        self.velocidad = 4.0
        
        # Animaciones
        self.animacion_correr = [
            'papeleo_andante/papeleo_andante_11.png',
            'papeleo_andante/papeleo_andante_12.png'
        ]
        
        self.animacion_atacar = [
            'papeleo_andante/papeleo_andante_11.png',
            'papeleo_andante/papeleo_andante_12.png'
        ]
        
        # Visual (un poco más pequeño)
        self.actor.scale = 0.8


class EnemigoTanque(Enemigo):
    """
    Enemigo lento pero con mucha vida y daño.
    """
    
    def __init__(self, x, y):
        """Inicializa un enemigo tanque."""
        super().__init__('papeleo_andante/papeleo_andante_11.png', x, y, velocidad=1.0)
        
        self.nombre = "Guardián Pesado"
        self.vida_maxima = 60  # Reducido de 120 a 60
        self.vida = 60
        self.energia = 60
        self.vida_actual = 60
        
        self.dano_ataque = 30
        self.defensa = 10
        self.rango_deteccion = 300
        self.rango_ataque = 70  # Reducido de 100 a 70
        self.cooldown_ataque = 2.5
        self.velocidad = 1.0
        
        # Animaciones
        self.animacion_correr = [
            'papeleo_andante/papeleo_andante_11.png',
            'papeleo_andante/papeleo_andante_12.png'
        ]
        
        self.animacion_atacar = [
            'papeleo_andante/papeleo_andante_11.png',
            'papeleo_andante/papeleo_andante_12.png'
        ]
        
        # Visual (más grande)
        self.actor.scale = 1.3
        
        # Muy difícil de empujar
        self.fuerza_retroceso = 0.5


class EnemigoVolador(Enemigo):
    """
    Enemigo volador exclusivo del Nivel 2.
    Vuela en patrones y ataca desde el aire.
    """
    
    def __init__(self, x, y):
        """Inicializa un enemigo volador."""
        super().__init__('papeleo_andante/papeleo_andante_11.png', x, y, velocidad=2.5)
        
        self.nombre = "Papelote Volador"
        self.es_volador = True
        self.vida_maxima = 25  # Reducido de 40 a 25
        self.vida = 25
        self.energia = 25
        self.vida_actual = 25
        
        self.dano_ataque = 12
        self.rango_deteccion = 600
        self.rango_ataque = 60  # Reducido de 80 a 60
        self.cooldown_ataque = 1.5
        self.velocidad = 2.5
        
        # Animaciones
        self.animacion_correr = [
            'papeleo_andante/papeleo_andante_11.png',
            'papeleo_andante/papeleo_andante_12.png'
        ]
        
        self.animacion_atacar = [
            'papeleo_andante/papeleo_andante_11.png',
            'papeleo_andante/papeleo_andante_12.png'
        ]
        
        # Patrón de vuelo
        self.altura_vuelo = y
        self.amplitud_vuelo = 100
        self.tiempo_vuelo = 0
        self.velocidad_vuelo = 2.0
        
        # Visual
        self.actor.scale = 0.9
    
    def actualizar_vuelo(self, dt):
        """Actualiza el patrón de vuelo."""
        self.tiempo_vuelo += dt * self.velocidad_vuelo
        import math
        self.actor.y = self.altura_vuelo + math.sin(self.tiempo_vuelo) * self.amplitud_vuelo


class EnemigoDistancia(Enemigo):
    """
    Enemigo que ataca a distancia (lanza proyectiles).
    """
    
    def __init__(self, x, y):
        """Inicializa un enemigo a distancia."""
        super().__init__('papeleo_andante/papeleo_andante_11.png', x, y, velocidad=1.5)
        
        self.nombre = "Lanzador de Papeles"
        self.vida_maxima = 30  # Reducido de 45 a 30
        self.vida = 30
        self.energia = 30
        self.vida_actual = 30
        
        self.dano_ataque = 8  # Proyectil
        self.rango_deteccion = 800
        self.rango_ataque = 500  # Ataca desde lejos
        self.cooldown_ataque = 3.0
        self.velocidad = 1.5
        
        # Animaciones
        self.animacion_correr = [
            'papeleo_andante/papeleo_andante_11.png',
            'papeleo_andante/papeleo_andante_12.png'
        ]
        
        self.animacion_atacar = [
            'papeleo_andante/papeleo_andante_11.png',
            'papeleo_andante/papeleo_andante_12.png'
        ]
        
        # Proyectiles
        self.proyectiles = []
        self.velocidad_proyectil = 5.0
        
        # Visual
        self.actor.scale = 1.1
    
    def lanzar_proyectil(self, objetivo_x, objetivo_y):
        """
        Lanza un proyectil hacia el objetivo.
        
        Args:
            objetivo_x (float): Posición X del objetivo
            objetivo_y (float): Posición Y del objetivo
        """
        import math
        
        # Calcular dirección
        dx = objetivo_x - self.actor.x
        dy = objetivo_y - self.actor.y
        distancia = math.sqrt(dx**2 + dy**2)
        
        if distancia > 0:
            dx /= distancia
            dy /= distancia
            
            proyectil = {
                'x': self.actor.x,
                'y': self.actor.y,
                'vx': dx * self.velocidad_proyectil,
                'vy': dy * self.velocidad_proyectil,
                'dano': self.dano_ataque,
                'activo': True
            }
            self.proyectiles.append(proyectil)
    
    def actualizar_proyectiles(self, dt):
        """Actualiza los proyectiles."""
        for proyectil in self.proyectiles[:]:
            if proyectil['activo']:
                proyectil['x'] += proyectil['vx'] * 60 * dt
                proyectil['y'] += proyectil['vy'] * 60 * dt
                
                # Remover si sale del rango
                if abs(proyectil['x'] - self.actor.x) > 1000 or abs(proyectil['y'] - self.actor.y) > 1000:
                    self.proyectiles.remove(proyectil)
    
    def verificar_colision_proyectil(self, jugador):
        """
        Verifica si algún proyectil golpea al jugador.
        
        Args:
            jugador: Personaje del jugador
            
        Returns:
            bool: True si hay colisión
        """
        for proyectil in self.proyectiles[:]:
            if proyectil['activo']:
                distancia = ((proyectil['x'] - jugador.actor.x)**2 + 
                           (proyectil['y'] - jugador.actor.y)**2)**0.5
                
                if distancia < 40:
                    jugador.recibir_dano(proyectil['dano'], self)
                    proyectil['activo'] = False
                    self.proyectiles.remove(proyectil)
                    return True
        return False


class Engrapadora(Enemigo):
    """
    Enemigo volador tipo engrapadora que planea y ataca en picada.
    Lanza proyectiles (grapas) al jugador.
    """
    
    def __init__(self, x, y):
        """Inicializa una engrapadora."""
        super().__init__('engranpadora/engranpadora_01.png', x, y, velocidad=2.0)
        
        self.nombre = "Engrapadora"
        self.es_volador = True
        self.vida_maxima = 35
        self.vida = 35
        self.energia = 35
        self.vida_actual = 35
        
        self.dano_ataque = 12
        self.rango_deteccion = 700
        self.rango_ataque = 500
        self.cooldown_ataque = 2.5
        self.velocidad = 2.0
        
        # Estados de la engrapadora
        self.planeando = True  # Si está planeando o en picada
        self.en_picada = False
        self.velocidad_picada = 5.0  # Reducido de 8.0 a 5.0
        self.altura_planeo = y  # Altura original de planeo
        self.cooldown_picada = 0  # Timer para evitar picadas constantes
        self.tiempo_entre_picadas = 5.0  # 5 segundos entre picadas
        
        # Animaciones
        self.animacion_base = ['engranpadora/engranpadora_01.png']
        
        self.animacion_planeo = ['engranpadora/engranpadora_9.png']
        
        self.animacion_picada = [
            'engranpadora/engranpadora_10.png',
            'engranpadora/engranpadora_11.png',
            'engranpadora/engranpadora_12.png'
        ]
        
        self.animacion_dano = [
            'engranpadora/engranpadora_20.png',
            'engranpadora/engranpadora_21.png'
        ]
        
        self.animacion_correr = self.animacion_planeo
        
        # Sistema de proyectiles (grapas)
        self.proyectiles = []
        self.imagen_proyectil = 'engranpadora/proyectil.png'
        self.velocidad_proyectil = 6.0
        
        # Parámetros de vuelo
        self.amplitud_vuelo = 30
        self.frecuencia_vuelo = 2.0
        self.tiempo_vuelo = 0
        
        # Los enemigos no tienen invulnerabilidad
        self.duracion_invulnerabilidad = 0
    
    def actualizar_vuelo(self, dt):
        """Actualiza el patrón de vuelo de la engrapadora."""
        if not self.en_picada:
            # Movimiento ondulatorio mientras planea
            self.tiempo_vuelo += dt
            offset_y = self.amplitud_vuelo * (1 + self.tiempo_vuelo * self.frecuencia_vuelo % 2)
            self.actor.y = self.altura_planeo + offset_y
    
    def iniciar_picada(self, jugador):
        """Inicia ataque en picada hacia el jugador."""
        if not self.en_picada and self.planeando:
            self.en_picada = True
            self.planeando = False
            self.animacion_correr = self.animacion_picada
    
    def actualizar_picada(self, jugador):
        """Actualiza el movimiento en picada."""
        if self.en_picada:
            # Moverse hacia el jugador en picada
            dx = jugador.actor.x - self.actor.x
            dy = jugador.actor.y - self.actor.y
            distancia = (dx**2 + dy**2)**0.5
            
            if distancia > 10:  # Solo mover si está lejos
                self.actor.x += (dx / distancia) * self.velocidad_picada
                self.actor.y += (dy / distancia) * self.velocidad_picada
            
            # Si llegó cerca del jugador, volver a planear inmediatamente
            if distancia < 100:
                self.en_picada = False
                self.planeando = True
                self.animacion_correr = self.animacion_planeo
                # Subir de nuevo
                self.altura_planeo = self.actor.y - 300
            # Si llegó muy abajo, también volver a planear
            elif self.actor.y >= self.altura_planeo + 400:
                self.en_picada = False
                self.planeando = True
                self.animacion_correr = self.animacion_planeo
                self.altura_planeo = self.actor.y - 200
    
    def lanzar_grapa(self, jugador):
        """Lanza una grapa (proyectil) hacia el jugador."""
        if len(self.proyectiles) < 3:  # Máximo 3 grapas al mismo tiempo
            dx = jugador.actor.x - self.actor.x
            dy = jugador.actor.y - self.actor.y
            distancia = (dx**2 + dy**2)**0.5
            
            if distancia > 0:
                proyectil = {
                    'x': self.actor.x,
                    'y': self.actor.y,
                    'vx': (dx / distancia) * self.velocidad_proyectil,
                    'vy': (dy / distancia) * self.velocidad_proyectil,
                    'dano': self.dano_ataque,
                    'activo': True
                }
                self.proyectiles.append(proyectil)
    
    def actualizar_proyectiles(self, dt):
        """Actualiza posiciones de los proyectiles."""
        for proyectil in self.proyectiles[:]:
            if proyectil['activo']:
                proyectil['x'] += proyectil['vx']
                proyectil['y'] += proyectil['vy']
                
                # Eliminar proyectiles muy lejanos
                if abs(proyectil['x'] - self.actor.x) > 1000 or abs(proyectil['y'] - self.actor.y) > 1000:
                    self.proyectiles.remove(proyectil)
    
    def verificar_colision_proyectil(self, jugador):
        """Verifica colisión de grapas con el jugador."""
        for proyectil in self.proyectiles[:]:
            if proyectil['activo']:
                distancia = ((proyectil['x'] - jugador.actor.x)**2 + 
                           (proyectil['y'] - jugador.actor.y)**2)**0.5
                
                if distancia < 40:
                    jugador.recibir_dano(proyectil['dano'], 0, origen_x=self.actor.x)
                    proyectil['activo'] = False
                    self.proyectiles.remove(proyectil)
                    return True
        return False
    
    def perseguir_jugador_con_colisiones(self, jugador, nivel_ancho, nivel_alto, colisiones):
        """Override: comportamiento especial de persecución para la engrapadora."""
        if not self.esta_vivo or self.aturdido:
            return
        
        # Actualizar cooldown de picada
        if self.cooldown_picada > 0:
            self.cooldown_picada -= 0.016  # Aproximadamente dt
        
        distancia_x = abs(self.actor.x - jugador.actor.x)
        distancia_y = abs(self.actor.y - jugador.actor.y)
        distancia_total = (distancia_x**2 + distancia_y**2)**0.5
        
        # Si está muy cerca del jugador y en picada, detener picada
        if distancia_total < 80 and self.en_picada:
            self.en_picada = False
            self.planeando = True
            self.animacion_correr = self.animacion_planeo
            self.altura_planeo = jugador.actor.y - 300
            self.cooldown_picada = self.tiempo_entre_picadas  # Resetear cooldown
        
        # Si detecta al jugador y está a media distancia, iniciar picada (con cooldown)
        if 150 < distancia_total < 400 and self.planeando and not self.en_picada and self.cooldown_picada <= 0:
            self.iniciar_picada(jugador)
        
        # Actualizar movimiento según el estado
        if self.en_picada:
            self.actualizar_picada(jugador)
        else:
            # Movimiento horizontal mientras planea (mantener distancia)
            if distancia_x > 100:  # Solo acercarse si está lejos
                if self.actor.x < jugador.actor.x:
                    self.actor.x += self.velocidad
                    self.mirando_derecha = True
                elif self.actor.x > jugador.actor.x:
                    self.actor.x -= self.velocidad
                    self.mirando_derecha = False
            else:
                # Si está muy cerca horizontalmente, alejarse un poco
                if self.actor.x < jugador.actor.x:
                    self.actor.x -= self.velocidad * 0.5
                else:
                    self.actor.x += self.velocidad * 0.5
        
        # Mantener dentro del nivel
        self.actor.x = max(50, min(self.actor.x, nivel_ancho - 50))
        self.actor.y = max(50, min(self.actor.y, nivel_alto - 50))
    
    def atacar_jugador(self, jugador):
        """Ataca al jugador lanzando grapas."""
        if not self.esta_vivo or self.aturdido:
            return False
        
        distancia = abs(self.actor.x - jugador.actor.x)
        
        if distancia <= self.rango_ataque and self.puede_atacar:
            self.lanzar_grapa(jugador)
            self.puede_atacar = False
            self.tiempo_desde_ataque = 0
            return False  # Las grapas hacen daño por separado
        
        return False
