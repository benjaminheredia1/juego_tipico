"""
Módulo para el jefe del nivel 3 - El Burócrata Supremo.
"""

from .base import Personaje
from pgzero.builtins import Actor
import random
import pygame
import math


class Sello:
    """
    Clase para los sellos mágicos que invoca el jefe.
    """
    
    def __init__(self, x, y):
        """
        Inicializa un sello.
        
        Args:
            x (float): Posición X
            y (float): Posición Y
        """
        self.actor = Actor('jefe_3/sello_rojo')
        self.actor.x = x
        self.actor.y = y
        self.tiempo_vida = 0
        self.duracion = 2.0  # Duración del sello antes de explotar
        self.activo = True
        self.exploto = False
        self.dano = 30
        self.radio_explosion = 150
        self.escala_actual = 0.1
        
    def actualizar(self, dt):
        """Actualiza el sello."""
        if not self.activo:
            return
            
        self.tiempo_vida += dt
        
        # Crecer progresivamente
        if self.tiempo_vida < self.duracion:
            self.escala_actual = 0.1 + (self.tiempo_vida / self.duracion) * 0.9
            self.actor.scale = self.escala_actual
        else:
            # Explotar
            if not self.exploto:
                self.exploto = True
                print(f"💥 Sello explotó en ({self.actor.x}, {self.actor.y})")
            self.activo = False
    
    def verificar_colision(self, jugador):
        """Verifica si el jugador está en el radio de explosión."""
        if self.exploto and self.activo:
            distancia = math.sqrt((jugador.actor.x - self.actor.x)**2 + 
                                 (jugador.actor.y - self.actor.y)**2)
            if distancia <= self.radio_explosion:
                return True
        return False


class Fantasma:
    """
    Clase para los fantasmas burócratas que invoca el jefe.
    """
    
    def __init__(self, x, y, jugador_x, jugador_y):
        """
        Inicializa un fantasma.
        
        Args:
            x (float): Posición inicial X
            y (float): Posición inicial Y
            jugador_x (float): Posición X del jugador (objetivo)
            jugador_y (float): Posición Y del jugador (objetivo)
        """
        self.actor = Actor('jefe_3/fantasma_01')
        self.actor.x = x
        self.actor.y = y
        
        # Animación
        self.animacion = [
            'jefe_3/fantasma_01',
            'jefe_3/fantasma_02',
            'jefe_3/fantasma_03',
            'jefe_3/fantasma_04'
        ]
        self.frame_actual = 0
        self.tiempo_animacion = 0
        self.velocidad_animacion = 0.15
        
        # Movimiento hacia el jugador
        dx = jugador_x - x
        dy = jugador_y - y
        distancia = math.sqrt(dx**2 + dy**2)
        
        if distancia > 0:
            self.velocidad_x = (dx / distancia) * 200  # Velocidad en píxeles/segundo
            self.velocidad_y = (dy / distancia) * 200
        else:
            self.velocidad_x = 0
            self.velocidad_y = 0
        
        self.activo = True
        self.dano = 15
        self.tiempo_vida = 0
        self.duracion_maxima = 5.0  # Desaparece después de 5 segundos
        
        # Sistema de vida para los fantasmas (compatible con sistema_combate)
        self.vida_actual = 10  # Poca vida para ser derrotables
        self.vida_maxima = 10
        self.energia = 10
        self.esta_vivo = True
        self.defensa = 0  # Sin defensa para ser fáciles de matar
        self.invulnerable = False
    
    def actualizar(self, dt):
        """Actualiza el fantasma."""
        if not self.activo:
            return
        
        # Actualizar animación
        self.tiempo_animacion += dt
        if self.tiempo_animacion >= self.velocidad_animacion:
            self.tiempo_animacion = 0
            self.frame_actual = (self.frame_actual + 1) % len(self.animacion)
            self.actor.image = self.animacion[self.frame_actual]
        
        # Mover hacia el objetivo
        self.actor.x += self.velocidad_x * dt
        self.actor.y += self.velocidad_y * dt
        
        # Verificar tiempo de vida
        self.tiempo_vida += dt
        if self.tiempo_vida >= self.duracion_maxima:
            self.activo = False
            self.esta_vivo = False
        
        # Verificar si murió
        if self.vida_actual <= 0:
            self.activo = False
            self.esta_vivo = False
    
    def recibir_dano(self, dano, defensa_atacante, origen_x=0):
        """
        Recibe daño y actualiza la vida (compatible con sistema_combate).
        
        Args:
            dano (int): Cantidad de daño a recibir
            defensa_atacante (int): Defensa del atacante (no usado)
            origen_x (float): Posición X del atacante (keyword argument)
        """
        if not self.activo or not self.esta_vivo or self.invulnerable:
            return
        
        self.vida_actual -= dano
        print(f"👻 Fantasma recibió {dano} de daño. Vida: {self.vida_actual}/{self.vida_maxima}")
        
        if self.vida_actual <= 0:
            self.activo = False
            self.esta_vivo = False
            print(f"💀 ¡Fantasma derrotado!")
    
    def verificar_colision(self, jugador):
        """Verifica colisión con el jugador."""
        if not self.activo:
            return False
        
        distancia = math.sqrt((jugador.actor.x - self.actor.x)**2 + 
                             (jugador.actor.y - self.actor.y)**2)
        if distancia <= 50:  # Radio de colisión
            self.activo = False
            self.esta_vivo = False
            return True
        return False


class JefeNivel3(Personaje):
    """
    Clase para el jefe del nivel 3 - El Burócrata Supremo.
    Un jefe que invoca sellos mágicos y fantasmas burócratas.
    """
    
    def __init__(self, x, y):
        """
        Inicializa al jefe del nivel 3.
        
        Args:
            x (int): Posición inicial en X
            y (int): Posición inicial en Y
        """
        super().__init__('jefe_3/burocrata_01', x, y, velocidad=2.5)
        
        # Características del jefe (UN SOLO GOLPE para testing)
        self.nombre = "Burócrata Supremo"
        self.tipo = "jefe"
        self.vida_maxima = 1  # Un solo golpe
        self.vida_actual = 1
        self.energia = 1
        self.dano = 20  # Reducido de 30
        self.defensa = 0   # Sin defensa para morir de 1 golpe
        self.rango_deteccion = 1000
        self.rango_ataque = 150
        self.dano_ataque = 20
        
        # Estados del jefe
        self.apareciendo = True
        self.tiempo_aparicion = 0
        self.duracion_aparicion = 0.04  # Reducido de 3.0 segundos
        
        # Animaciones
        self.animacion_aparicion = [
            'jefe_3/burocrata_01',
            'jefe_3/burocrata_02',
            'jefe_3/burocrata_03',
            'jefe_3/burocrata_04',
            'jefe_3/burocrata_11'
        ]
        
        self.animacion_idle = [
            'jefe_3/burocrata_01',
            'jefe_3/burocrata_02'
        ]
        
        self.animacion_ataque_cuerpo = [
            'jefe_3/burocrata_11',
            'jefe_3/burocrata_12'
        ]
        
        self.animacion_invocacion = [
            'jefe_3/burocrata_01',
            'jefe_3/burocrata_02',
            'jefe_3/burocrata_03',
            'jefe_3/burocrata_04'
        ]
        
        # Control de animaciones
        self.frame_actual_aparicion = 0
        self.tiempo_animacion_aparicion = 0
        self.velocidad_animacion_aparicion = 0.3
        
        self.frame_actual_idle = 0
        self.tiempo_animacion_idle = 0
        self.velocidad_animacion_idle = 0.5
        
        self.frame_actual_ataque = 0
        self.tiempo_animacion_ataque = 0
        self.velocidad_animacion_ataque = 0.2
        
        # Sistema de ataques especiales
        self.sellos = []
        self.fantasmas = []
        self.cooldown_sello = 0
        self.tiempo_entre_sellos = 4.0
        self.cooldown_fantasmas = 0
        self.tiempo_entre_fantasmas = 8.0
        
        # Ataque cuerpo a cuerpo
        self.atacando_cuerpo = False
        self.cooldown_ataque_cuerpo = 0
        self.tiempo_entre_ataques_cuerpo = 2.0
        
        # Efecto de temblor
        self.causando_temblor = False
        self.intensidad_temblor = 0
        
        # Escala del jefe (más grande que enemigos normales)
        self.actor.scale = 1.5
        
        # Invulnerabilidad durante aparición
        self.invulnerable = True
        
        print(f"👹 {self.nombre} ha aparecido! Vida: {self.vida_maxima}")
    
    def actualizar_aparicion(self, dt):
        """Actualiza la animación de aparición con temblor."""
        self.tiempo_aparicion += dt
        
        # Actualizar animación de aparición
        self.tiempo_animacion_aparicion += dt
        if self.tiempo_animacion_aparicion >= self.velocidad_animacion_aparicion:
            self.tiempo_animacion_aparicion = 0
            self.frame_actual_aparicion += 1
            
            if self.frame_actual_aparicion < len(self.animacion_aparicion):
                self.actor.image = self.animacion_aparicion[self.frame_actual_aparicion]
            else:
                # Terminar aparición
                self.apareciendo = False
                self.invulnerable = False
                self.causando_temblor = False
                print(f"⚔️ {self.nombre} está listo para la batalla!")
        
        # Efecto de temblor durante aparición
        if self.tiempo_aparicion < self.duracion_aparicion:
            self.causando_temblor = True
            # Intensidad del temblor aumenta al inicio y disminuye al final
            progreso = self.tiempo_aparicion / self.duracion_aparicion
            if progreso < 0.5:
                self.intensidad_temblor = int(20 * (progreso * 2))
            else:
                self.intensidad_temblor = int(20 * (2 - progreso * 2))
        else:
            self.causando_temblor = False
            self.intensidad_temblor = 0
    
    def actualizar_idle(self, dt):
        """Actualiza la animación idle."""
        self.tiempo_animacion_idle += dt
        if self.tiempo_animacion_idle >= self.velocidad_animacion_idle:
            self.tiempo_animacion_idle = 0
            self.frame_actual_idle = (self.frame_actual_idle + 1) % len(self.animacion_idle)
            self.actor.image = self.animacion_idle[self.frame_actual_idle]
    
    def invocar_sello(self, jugador_x, jugador_y):
        """
        Invoca un sello mágico en el suelo.
        
        Args:
            jugador_x (float): Posición X del jugador
            jugador_y (float): Posición Y del jugador
        """
        # Crear sello cerca del jugador
        offset_x = random.randint(-200, 200)
        offset_y = random.randint(-200, 200)
        
        sello = Sello(jugador_x + offset_x, jugador_y + offset_y)
        self.sellos.append(sello)
        
        print(f"🔴 {self.nombre} invocó un sello rojo!")
    
    def invocar_fantasmas(self, jugador_x, jugador_y):
        """
        Invoca 3-5 fantasmas burócratas.
        
        Args:
            jugador_x (float): Posición X del jugador
            jugador_y (float): Posición Y del jugador
        """
        num_fantasmas = random.randint(3, 5)
        
        # REPRODUCIR SONIDO ÉPICO al invocar fantasmas
        try:
            import pygame
            sonido_invocacion = pygame.mixer.Sound('songs/rlaunch.wav')
            sonido_invocacion.set_volume(0.5)
            sonido_invocacion.play()
        except Exception as e:
            print(f"⚠️ No se pudo reproducir sonido de invocación: {e}")
        
        for i in range(num_fantasmas):
            # Spawn en círculo alrededor del jefe
            angulo = (2 * math.pi / num_fantasmas) * i
            radio = 300
            x = self.actor.x + math.cos(angulo) * radio
            y = self.actor.y + math.sin(angulo) * radio
            
            fantasma = Fantasma(x, y, jugador_x, jugador_y)
            self.fantasmas.append(fantasma)
        
        print(f"👻 {self.nombre} invocó {num_fantasmas} fantasmas burócratas!")
    
    def atacar_cuerpo_a_cuerpo(self):
        """Inicia el ataque cuerpo a cuerpo."""
        self.atacando_cuerpo = True
        self.frame_actual_ataque = 0
        self.tiempo_animacion_ataque = 0
        print(f"⚔️ {self.nombre} ataca cuerpo a cuerpo!")
    
    def actualizar_ataque_cuerpo(self, dt):
        """Actualiza la animación de ataque cuerpo a cuerpo."""
        self.tiempo_animacion_ataque += dt
        
        if self.tiempo_animacion_ataque >= self.velocidad_animacion_ataque:
            self.tiempo_animacion_ataque = 0
            self.frame_actual_ataque += 1
            
            if self.frame_actual_ataque < len(self.animacion_ataque_cuerpo):
                self.actor.image = self.animacion_ataque_cuerpo[self.frame_actual_ataque]
            else:
                # Terminar ataque
                self.atacando_cuerpo = False
                self.frame_actual_ataque = 0
    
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
        
        # Actualizar invulnerabilidad
        self.actualizar_invulnerabilidad(dt)
        
        # Actualizar animación de aparición
        if self.apareciendo:
            self.actualizar_aparicion(dt)
            return
        
        # Actualizar ataque cuerpo a cuerpo
        if self.atacando_cuerpo:
            self.actualizar_ataque_cuerpo(dt)
        else:
            # Actualizar idle
            self.actualizar_idle(dt)
        
        # Actualizar cooldowns
        if self.cooldown_sello > 0:
            self.cooldown_sello -= dt
        
        if self.cooldown_fantasmas > 0:
            self.cooldown_fantasmas -= dt
        
        if self.cooldown_ataque_cuerpo > 0:
            self.cooldown_ataque_cuerpo -= dt
        
        # Actualizar sellos
        for sello in self.sellos[:]:
            sello.actualizar(dt)
            if not sello.activo:
                self.sellos.remove(sello)
        
        # Actualizar fantasmas
        for fantasma in self.fantasmas[:]:
            fantasma.actualizar(dt)
            if not fantasma.activo:
                self.fantasmas.remove(fantasma)
        
        # Calcular distancia al jugador
        distancia_x = abs(self.actor.x - jugador.actor.x)
        distancia_y = abs(self.actor.y - jugador.actor.y)
        distancia = math.sqrt(distancia_x**2 + distancia_y**2)
        
        # IA del jefe
        if distancia < self.rango_ataque and self.cooldown_ataque_cuerpo <= 0:
            # Ataque cuerpo a cuerpo
            self.atacar_cuerpo_a_cuerpo()
            self.cooldown_ataque_cuerpo = self.tiempo_entre_ataques_cuerpo
            
            # Causar daño si está en rango
            if distancia < 100:
                jugador.recibir_dano(self.dano_ataque, jugador.defensa, self.actor.x)
        
        elif distancia < 600 and self.cooldown_sello <= 0:
            # Invocar sello
            self.invocar_sello(jugador.actor.x, jugador.actor.y)
            self.cooldown_sello = self.tiempo_entre_sellos
        
        elif distancia < 800 and self.cooldown_fantasmas <= 0:
            # Invocar fantasmas
            self.invocar_fantasmas(jugador.actor.x, jugador.actor.y)
            self.cooldown_fantasmas = self.tiempo_entre_fantasmas
        
        else:
            # Moverse hacia el jugador
            if distancia > self.rango_ataque:
                dx = 0
                dy = 0
                
                if self.actor.x < jugador.actor.x:
                    dx = self.velocidad
                    self.mirando_derecha = True
                elif self.actor.x > jugador.actor.x:
                    dx = -self.velocidad
                    self.mirando_derecha = False
                
                if self.actor.y < jugador.actor.y:
                    dy = self.velocidad
                elif self.actor.y > jugador.actor.y:
                    dy = -self.velocidad
                
                # Mover sin colisiones con el jugador
                self.mover(dx, dy, nivel_ancho, nivel_alto, colisiones=None)
    
    def verificar_colisiones(self, jugador):
        """
        Verifica colisiones de sellos y fantasmas con el jugador.
        
        Args:
            jugador: Personaje del jugador
            
        Returns:
            bool: True si hubo colisión que causó daño
        """
        hubo_dano = False
        
        # Verificar colisiones con sellos
        for sello in self.sellos[:]:
            if sello.verificar_colision(jugador):
                jugador.recibir_dano(sello.dano, jugador.defensa, self.actor.x)
                self.sellos.remove(sello)
                hubo_dano = True
        
        # Verificar colisiones con fantasmas
        for fantasma in self.fantasmas[:]:
            if fantasma.verificar_colision(jugador):
                jugador.recibir_dano(fantasma.dano, jugador.defensa, self.actor.x)
                hubo_dano = True
        
        return hubo_dano
    
    def obtener_temblor(self):
        """
        Retorna la intensidad del temblor de pantalla.
        
        Returns:
            int: Intensidad del temblor (0 si no hay temblor)
        """
        return self.intensidad_temblor if self.causando_temblor else 0
    
    def dibujar_extras(self, screen, camera_x, camera_y):
        """
        Dibuja los sellos y fantasmas.
        
        Args:
            screen: Superficie de pygame
            camera_x (float): Posición X de la cámara
            camera_y (float): Posición Y de la cámara
        """
        # Dibujar sellos
        for sello in self.sellos:
            if sello.activo:
                x_pantalla = sello.actor.x - camera_x
                y_pantalla = sello.actor.y - camera_y
                
                # Dibujar el sello
                screen.blit(sello.actor._surf, 
                           (x_pantalla - sello.actor.width//2, 
                            y_pantalla - sello.actor.height//2))
                
                # Dibujar indicador de explosión inminente
                if sello.tiempo_vida > sello.duracion * 0.7:
                    import pygame
                    color = (255, 0, 0) if int(sello.tiempo_vida * 10) % 2 == 0 else (255, 100, 100)
                    pygame.draw.circle(screen.surface, color,
                                     (int(x_pantalla), int(y_pantalla)), 
                                     sello.radio_explosion, 3)
        
        # Dibujar fantasmas
        for fantasma in self.fantasmas:
            if fantasma.activo:
                x_pantalla = fantasma.actor.x - camera_x
                y_pantalla = fantasma.actor.y - camera_y
                screen.blit(fantasma.actor._surf, 
                           (x_pantalla - fantasma.actor.width//2, 
                            y_pantalla - fantasma.actor.height//2))
