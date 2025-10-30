"""
Módulo para el jefe del nivel 1.
"""

from .base import Personaje
from pgzero.builtins import Actor
import random
import pygame


class Proyectil:
    """
    Clase para los proyectiles lanzados por el jefe.
    """
    
    def __init__(self, x, y, velocidad_x, tipo='papele1'):
        """
        Inicializa un proyectil.
        
        Args:
            x (float): Posición inicial X
            y (float): Posición inicial Y
            velocidad_x (float): Velocidad horizontal
            tipo (str): Tipo de proyectil ('papele1' o 'papeleta2')
        """
        imagen = f'jefe_1/{tipo}.png'
        self.actor = Actor(imagen)
        self.actor.x = x
        self.actor.y = y
        self.velocidad_x = velocidad_x
        self.velocidad_y = 0
        self.gravedad = 15  # Gravedad para trayectoria parabólica
        self.activo = True
        self.dano = 20
        
    def actualizar(self, dt):
        """
        Actualiza la posición del proyectil.
        
        Args:
            dt (float): Delta time
        """
        if not self.activo:
            return
            
        # Aplicar velocidad horizontal
        self.actor.x += self.velocidad_x * dt * 60
        
        # Aplicar gravedad (trayectoria parabólica)
        self.velocidad_y += self.gravedad * dt
        self.actor.y += self.velocidad_y * dt * 60
        
        # Desactivar si sale de la pantalla o cae al suelo
        if self.actor.y > 500 or self.actor.x < -100 or self.actor.x > 55000:
            self.activo = False
    
    def dibujar(self, screen, camera_x, camera_y):
        """
        Dibuja el proyectil en pantalla.
        
        Args:
            screen: Superficie de pygame
            camera_x (float): Posición X de la cámara
            camera_y (float): Posición Y de la cámara
        """
        if self.activo:
            x_pantalla = self.actor.x - camera_x
            y_pantalla = self.actor.y - camera_y
            screen.blit(self.actor._surf, (x_pantalla - self.actor.width//2, y_pantalla - self.actor.height//2))


class JefeNivel1(Personaje):
    """
    Clase para el jefe del primer nivel.
    """
    
    def __init__(self, x, y):
        """
        Inicializa al jefe del nivel 1.
        
        Args:
            x (int): Posición inicial en X
            y (int): Posición inicial en Y
        """
        super().__init__('jefe_1/jefe1.png', x, y, velocidad=3)
        
        # Características del jefe
        self.nombre = "Jefe Nivel 1"
        self.tipo = "jefe"
        self.vida_maxima = 500
        self.vida_actual = 500
        self.energia = 500
        self.dano = 25
        self.defensa = 10
        self.rango_deteccion = 800
        self.rango_ataque = 100
        self.dano_ataque = 25
        
        # Animaciones
        self.animacion_aparicion = ['jefe_1/jefe1.png', 'jefe_1/jefe2.png']
        self.animacion_idle = ['jefe_1/jefe1.png', 'jefe_1/jefe2.png']  # Usar las mismas para idle
        self.animacion_caminar = ['jefe_1/jefe1.png', 'jefe_1/jefe2.png']  # Usar las mismas para caminar
        self.animacion_golpear = [
            'jefe_1/jefe_golpeo1.png',
            'jefe_1/jefe_golpeo2.png',
            'jefe_1/jefe_golpeo3.png',
            'jefe_1/jefe_golpeo4.png'
        ]
        self.animacion_lanzar = [
            'jefe_1/jefe20.png', 'jefe_1/jefe21.png', 'jefe_1/jefe22.png',
            'jefe_1/jefe23.png', 'jefe_1/jefe24.png', 'jefe_1/jefe25.png',
            'jefe_1/jefe26.png'
        ]
        self.animacion_elevar = [
            'jefe_1/jefe30.png',
            'jefe_1/jefe31.png',
            'jefe_1/jefe32.png'
        ]
        self.animacion_dano1 = ['jefe_1/jefe_100.png', 'jefe_1/jefe_101.png']
        self.animacion_dano2 = ['jefe_1/jefe_200.png', 'jefe_1/jefe_201.png', 'jefe_1/jefe_202.png']
        self.imagen_lanzando = 'jefe_1/jefe_110.png'
        
        # Estados del jefe
        self.estado = "apareciendo"  # apareciendo, idle, persiguiendo, golpeando, lanzando, elevado
        self.tiempo_estado = 0
        self.tiempo_animacion_estado = 0
        self.frame_estado = 0
        
        # Sistema de ataque
        self.puede_atacar = True
        self.cooldown_ataque = 2.0
        self.tiempo_desde_ataque = 0
        
        # Sistema de lanzamiento de proyectiles
        self.proyectiles = []
        self.puede_lanzar = True
        self.cooldown_lanzar = 5.0
        self.tiempo_desde_lanzar = 0
        
        # Sistema de elevación
        self.elevado = False
        self.tiempo_elevado = 0
        self.duracion_elevacion = 3.0
        self.altura_elevacion = 200
        self.y_original = y
        
        # Patrones de ataque
        self.patron_actual = 0
        self.patrones = ['golpear', 'lanzar', 'elevar']
        
        # Sonido de golpe (si está disponible)
        try:
            self.sonido_golpe = pygame.mixer.Sound('/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/golpe.mp3')
            self.sonido_golpe.set_volume(0.5)
        except:
            self.sonido_golpe = None
    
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
        distancia = abs(self.actor.x - jugador.actor.x)
        return distancia <= self.rango_ataque
    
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
        El jefe ataca al jugador (usado por sistema_combate).
        
        Args:
            jugador: Personaje del jugador
            
        Returns:
            bool: True si realizó el ataque
        """
        # El jefe usa su propio sistema de ataque en su método actualizar
        # Este método existe solo para compatibilidad con sistema_combate
        return False
    
    def perseguir_jugador_con_colisiones(self, jugador, nivel_ancho, nivel_alto, colisiones):
        """
        El jefe persigue al jugador (usado por sistema_combate).
        
        Args:
            jugador: Personaje del jugador
            nivel_ancho (int): Ancho del nivel
            nivel_alto (int): Alto del nivel
            colisiones (list): Lista de colisiones
        """
        # El jefe usa su propio sistema de movimiento en su método actualizar
        # Este método existe solo para compatibilidad con sistema_combate
        pass
    
    def actualizar(self, dt, jugador, nivel_ancho, nivel_alto):
        """
        Actualiza el comportamiento del jefe.
        
        Args:
            dt (float): Delta time
            jugador: Personaje del jugador
            nivel_ancho (int): Ancho del nivel
            nivel_alto (int): Alto del nivel
        """
        if not self.esta_vivo:
            return
        
        # Actualizar invulnerabilidad y aturdimiento
        self.actualizar_invulnerabilidad(dt)
        self.actualizar_aturdimiento(dt)
        
        # Actualizar proyectiles
        for proyectil in self.proyectiles[:]:
            proyectil.actualizar(dt)
            if not proyectil.activo:
                self.proyectiles.remove(proyectil)
        
        # Actualizar según estado
        self.tiempo_estado += dt
        
        if self.estado == "apareciendo":
            self._actualizar_aparicion(dt)
        elif self.estado == "idle":
            self._actualizar_idle(dt, jugador)
        elif self.estado == "persiguiendo":
            self._actualizar_persecucion(dt, jugador, nivel_ancho, nivel_alto)
        elif self.estado == "golpeando":
            self._actualizar_golpeo(dt, jugador)
        elif self.estado == "lanzando":
            self._actualizar_lanzamiento(dt, jugador)
        elif self.estado == "elevado":
            self._actualizar_elevacion(dt, jugador)
        
        # Actualizar cooldowns
        if not self.puede_atacar:
            self.tiempo_desde_ataque += dt
            if self.tiempo_desde_ataque >= self.cooldown_ataque:
                self.puede_atacar = True
                self.tiempo_desde_ataque = 0
        
        if not self.puede_lanzar:
            self.tiempo_desde_lanzar += dt
            if self.tiempo_desde_lanzar >= self.cooldown_lanzar:
                self.puede_lanzar = True
                self.tiempo_desde_lanzar = 0
    
    def _actualizar_aparicion(self, dt):
        """Animación de aparición del jefe."""
        self.tiempo_animacion_estado += dt
        
        if self.tiempo_animacion_estado >= 0.3:
            self.frame_estado = (self.frame_estado + 1) % len(self.animacion_aparicion)
            self.actor.image = self.animacion_aparicion[self.frame_estado]
            self.tiempo_animacion_estado = 0
        
        if self.tiempo_estado >= 2.0:
            self.estado = "idle"
            self.tiempo_estado = 0
    
    def _actualizar_idle(self, dt, jugador):
        """Estado de espera."""
        # Animar idle
        self.tiempo_animacion_estado += dt
        
        if self.tiempo_animacion_estado >= 0.5:
            self.frame_estado = (self.frame_estado + 1) % len(self.animacion_idle)
            self.actor.image = self.animacion_idle[self.frame_estado]
            self.tiempo_animacion_estado = 0
        
        distancia = abs(self.actor.x - jugador.actor.x)
        
        if distancia <= self.rango_deteccion:
            self.estado = "persiguiendo"
            self.tiempo_estado = 0
            self.frame_estado = 0
    
    def _actualizar_persecucion(self, dt, jugador, nivel_ancho, nivel_alto):
        """Persigue al jugador."""
        if self.aturdido:
            return
        
        # Animar mientras camina
        self.tiempo_animacion_estado += dt
        
        if self.tiempo_animacion_estado >= 0.2:
            self.frame_estado = (self.frame_estado + 1) % len(self.animacion_caminar)
            self.actor.image = self.animacion_caminar[self.frame_estado]
            self.tiempo_animacion_estado = 0
        
        distancia = abs(self.actor.x - jugador.actor.x)
        
        # Si está en rango de ataque, decidir qué hacer
        if distancia <= self.rango_ataque and self.puede_atacar:
            self.estado = "golpeando"
            self.tiempo_estado = 0
            self.frame_estado = 0
            self.tiempo_animacion_estado = 0
            return
        
        # Si está a media distancia y puede lanzar, lanzar proyectiles
        if 200 < distancia <= 600 and self.puede_lanzar and random.random() < 0.3:
            self.estado = "lanzando"
            self.tiempo_estado = 0
            self.frame_estado = 0
            self.tiempo_animacion_estado = 0
            return
        
        # Si la vida está baja, elevarse
        if self.vida_actual < self.vida_maxima * 0.3 and not self.elevado and random.random() < 0.1:
            self.estado = "elevado"
            self.tiempo_estado = 0
            self.frame_estado = 0
            self.tiempo_animacion_estado = 0
            self.elevado = True
            return
        
        # Moverse hacia el jugador
        dx = 0
        if self.actor.x < jugador.actor.x:
            dx = self.velocidad
            self.mirando_derecha = True
        elif self.actor.x > jugador.actor.x:
            dx = -self.velocidad
            self.mirando_derecha = False
        
        if dx != 0:
            self.mover(dx, 0, nivel_ancho, nivel_alto, [jugador])
    
    def _actualizar_golpeo(self, dt, jugador):
        """Animación de golpeo."""
        self.tiempo_animacion_estado += dt
        
        if self.tiempo_animacion_estado >= 0.15:
            self.frame_estado += 1
            
            if self.frame_estado < len(self.animacion_golpear):
                self.actor.image = self.animacion_golpear[self.frame_estado]
                
                # En el frame 2, hacer daño al jugador si está cerca
                if self.frame_estado == 2:
                    distancia = abs(self.actor.x - jugador.actor.x)
                    if distancia <= self.rango_ataque:
                        jugador.recibir_dano(self.dano_ataque, jugador.defensa, origen_x=self.actor.x)
                        if self.sonido_golpe:
                            self.sonido_golpe.play()
            else:
                # Terminar animación
                self.estado = "persiguiendo"
                self.tiempo_estado = 0
                self.frame_estado = 0
                self.puede_atacar = False
            
            self.tiempo_animacion_estado = 0
    
    def _actualizar_lanzamiento(self, dt, jugador):
        """Animación de lanzamiento de proyectiles."""
        self.tiempo_animacion_estado += dt
        
        if self.tiempo_animacion_estado >= 0.1:
            self.frame_estado += 1
            
            if self.frame_estado < len(self.animacion_lanzar):
                self.actor.image = self.animacion_lanzar[self.frame_estado]
                
                # En el frame 5, lanzar proyectiles
                if self.frame_estado == 5:
                    self._lanzar_proyectiles(jugador)
            else:
                # Terminar animación
                self.estado = "persiguiendo"
                self.tiempo_estado = 0
                self.frame_estado = 0
                self.puede_lanzar = False
            
            self.tiempo_animacion_estado = 0
    
    def _actualizar_elevacion(self, dt, jugador):
        """Estado elevado en el aire."""
        self.tiempo_animacion_estado += dt
        
        # Animar elevación
        if self.tiempo_animacion_estado >= 0.2:
            self.frame_estado = (self.frame_estado + 1) % len(self.animacion_elevar)
            self.actor.image = self.animacion_elevar[self.frame_estado]
            self.tiempo_animacion_estado = 0
        
        # Elevarse gradualmente
        if self.tiempo_estado < 1.0:
            velocidad_elevacion = self.altura_elevacion / 1.0
            self.actor.y -= velocidad_elevacion * dt
        
        # Lanzar proyectiles mientras está elevado
        self.tiempo_elevado += dt
        if self.tiempo_elevado >= 1.0:
            self._lanzar_proyectiles(jugador)
            self.tiempo_elevado = 0
        
        # Volver al suelo después de un tiempo
        if self.tiempo_estado >= self.duracion_elevacion:
            velocidad_caida = self.altura_elevacion / 0.5
            self.actor.y += velocidad_caida * dt
            
            if self.actor.y >= self.y_original:
                self.actor.y = self.y_original
                self.estado = "persiguiendo"
                self.tiempo_estado = 0
                self.frame_estado = 0
    
    def _lanzar_proyectiles(self, jugador):
        """Lanza proyectiles hacia el jugador."""
        # Mostrar imagen de lanzamiento
        self.actor.image = self.imagen_lanzando
        
        # Determinar dirección
        direccion = 1 if jugador.actor.x > self.actor.x else -1
        
        # Lanzar 3 proyectiles con diferentes trayectorias
        for i in range(3):
            tipo = random.choice(['papele1', 'papeleta2'])
            velocidad_x = direccion * (10 + i * 2)
            velocidad_y_inicial = -8 - i * 2
            
            proyectil = Proyectil(self.actor.x, self.actor.y - 50, velocidad_x, tipo)
            proyectil.velocidad_y = velocidad_y_inicial
            self.proyectiles.append(proyectil)
    
    def recibir_dano(self, dano, defensa_atacante, origen_x=0):
        """
        Recibe daño y actualiza animación.
        
        Args:
            dano (int): Cantidad de daño
            defensa_atacante (int): Defensa del atacante
            origen_x (float): Posición X del origen del daño
        """
        # Llamar al método padre
        super().recibir_dano(dano, defensa_atacante, origen_x)
        
        # Cambiar animación según vida restante
        if self.esta_vivo:
            if self.vida_actual < self.vida_maxima * 0.5:
                # Usar animación de daño 2 si tiene menos del 50% de vida
                animacion = random.choice(self.animacion_dano2)
            else:
                # Usar animación de daño 1
                animacion = random.choice(self.animacion_dano1)
            
            self.actor.image = animacion
    
    def verificar_colision_proyectiles(self, jugador):
        """
        Verifica colisiones de los proyectiles con el jugador.
        
        Args:
            jugador: Personaje del jugador
            
        Returns:
            bool: True si algún proyectil golpeó
        """
        hubo_golpe = False
        
        for proyectil in self.proyectiles[:]:
            if not proyectil.activo:
                continue
            
            # Verificar colisión circular
            distancia = ((proyectil.actor.x - jugador.actor.x) ** 2 + 
                        (proyectil.actor.y - jugador.actor.y) ** 2) ** 0.5
            
            if distancia < 50:  # Radio de colisión
                jugador.recibir_dano(proyectil.dano, jugador.defensa, origen_x=proyectil.actor.x)
                proyectil.activo = False
                hubo_golpe = True
                
                if self.sonido_golpe:
                    self.sonido_golpe.play()
        
        return hubo_golpe
    
    def dibujar_proyectiles(self, screen, camera_x, camera_y):
        """
        Dibuja todos los proyectiles.
        
        Args:
            screen: Superficie de pygame
            camera_x (float): Posición X de la cámara
            camera_y (float): Posición Y de la cámara
        """
        for proyectil in self.proyectiles:
            proyectil.dibujar(screen, camera_x, camera_y)
