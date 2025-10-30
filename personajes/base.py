"""
Clase base para todos los personajes del juego.
"""

import pygame
from pgzero.builtins import Actor
from config import WINDOW_WIDTH as WIDTH, WINDOW_HEIGHT as HEIGHT


class Personaje:
    """
    Clase base para todos los personajes del juego.
    Proporciona funcionalidad común de movimiento, animación y volteo.
    """
    
    def __init__(self, imagen_inicial, x, y, velocidad=5):
        """
        Inicializa el personaje base.
        
        Args:
            imagen_inicial (str): Ruta de la imagen inicial del personaje
            x (int): Posición inicial en X
            y (int): Posición inicial en Y
            velocidad (int): Velocidad de movimiento
        """
        self.actor = Actor(imagen_inicial)
        self.actor.pos = x, y
        
        self.velocidad = velocidad
        self.mirando_derecha = True

        # Animación de correr - debe ser definida por las clases hijas
        self.animacion_correr = []
        self.frame_actual = 0
        self.tiempo_animacion = 0
        self.TIEMPO_ENTRE_FRAMES = 0.1
        
        # Animación de ataque - debe ser definida por las clases hijas
        self.animacion_atacar = []
        self.frame_actual_atacar = 0
        self.tiempo_animacion_atacar = 0
        self.TIEMPO_ENTRE_FRAMES_ATACAR = 0.12
        self.atacando = False
        self.duracion_ataque = 0.6  # Duración total del ataque
        self.tiempo_ataque = 0
        
        # Animación de baile - debe ser definida por las clases hijas
        self.animacion_bailar = []
        self.frame_actual_bailar = 0
        self.tiempo_animacion_bailar = 0
        self.TIEMPO_ENTRE_FRAMES_BAILAR = 0.25
        self.bailando = False
        self.tiempo_quieto = 0  # Tiempo que lleva quieto
        self.TIEMPO_PARA_BAILAR = 2.0  # Segundos quieto antes de bailar
        
        # Animación de daño - debe ser definida por las clases hijas
        self.animacion_dano = []
        self.frame_actual_dano = 0
        self.tiempo_animacion_dano = 0
        self.TIEMPO_ENTRE_FRAMES_DANO = 0.08  # Más rápido para menos duración
        self.recibiendo_dano = False
        self.tiempo_dano = 0
        
        # Volteo
        self.volteando = False
        self.tiempo_volteo = 0
        self.DURACION_VOLTEO = 0.3
        
        # Estado del personaje
        self.vivo = True
        self.esta_vivo = True
        self.energia = 100
        self.vida_actual = 100
        self.puntos = 0
        
        # Sistema de invulnerabilidad
        self.invulnerable = False
        self.tiempo_invulnerabilidad = 0
        self.duracion_invulnerabilidad = 0.8  # 0.8 segundos de invulnerabilidad (más corto)
        self.tiempo_parpadeo = 0
        self.visible_parpadeo = True  # Para el efecto de parpadeo
        
        # Sistema de aturdimiento (stun) para enemigos
        self.aturdido = False
        self.tiempo_aturdimiento = 0
        self.duracion_aturdimiento = 0.5  # 0.5 segundos aturdido al ser golpeado
    
    def mover(self, dx, dy, nivel_ancho=54000, nivel_alto=18000, colisiones=None, retroceso_colision=True):
        """
        Mueve al personaje y actualiza su dirección.
        
        Args:
            dx (int): Cambio en X
            dy (int): Cambio en Y
            nivel_ancho (int): Ancho del nivel (mundo)
            nivel_alto (int): Alto del nivel (mundo)
            colisiones (list): Lista de objetos con los que verificar colisión
            retroceso_colision (bool): Si True, retrocede al colisionar; si False, se detiene
        """
        # Guardar posición anterior (ambas coordenadas)
        pos_anterior_x = self.actor.x
        pos_anterior_y = self.actor.y
        
        # Intentar mover
        self.actor.x += dx
        self.actor.y += dy
        
        # Verificar colisiones si se proporcionó una lista
        if colisiones:
            for objeto in colisiones:
                if self.colisiona_con(objeto):
                    if retroceso_colision:
                        # Retroceder muy poco para evitar bugeos
                        fuerza_retroceso = 2  # Píxeles de retroceso MUY reducido
                        
                        # Determinar dirección del retroceso (SOLO EN X)
                        if self.actor.x < objeto.actor.x:
                            # El objeto está a la derecha, retroceder a la izquierda
                            self.actor.x = pos_anterior_x - fuerza_retroceso
                        else:
                            # El objeto está a la izquierda, retroceder a la derecha
                            self.actor.x = pos_anterior_x + fuerza_retroceso
                        
                        # IMPORTANTE: Restaurar Y original si no había movimiento vertical
                        if dy == 0:
                            self.actor.y = pos_anterior_y
                    else:
                        # Solo revertir movimiento sin retroceso adicional
                        self.actor.x = pos_anterior_x
                        # Restaurar Y si no había movimiento vertical
                        if dy == 0:
                            self.actor.y = pos_anterior_y
                    break
        
        # Actualizar dirección según movimiento horizontal
        if dx < 0:
            self.mirando_derecha = False
        elif dx > 0:
            self.mirando_derecha = True
        
        # Mantener dentro de los límites del mundo del nivel
        self.actor.x = max(self.actor.width/2, min(nivel_ancho - self.actor.width/2, self.actor.x))
        
        # Mantener Y dentro de límites del nivel - SOLO si hay movimiento vertical
        if dy != 0:
            self.actor.y = max(self.actor.height/2, min(nivel_alto - self.actor.height/2, self.actor.y))
        else:
            # Si no hay movimiento vertical, asegurar que Y no cambió
            if self.actor.y != pos_anterior_y:
                print(f"DEBUG mover(): Y cambió de {pos_anterior_y} a {self.actor.y} sin movimiento vertical! Restaurando...")
            self.actor.y = pos_anterior_y
    
    def colisiona_con(self, otro):
        """
        Verifica si este personaje colisiona con otro.
        
        Args:
            otro (Personaje): Otro personaje
            
        Returns:
            bool: True si hay colisión
        """
        # Calcular distancia horizontal y vertical
        distancia_x = abs(self.actor.x - otro.actor.x)
        distancia_y = abs(self.actor.y - otro.actor.y)
        
        # Ancho promedio de colisión - MUY reducido para permitir superposición
        radio_colision_x = (self.actor.width + otro.actor.width) / 2 * 0.3  # 0.3 para permitir MÁS cercanía
        radio_colision_y = (self.actor.height + otro.actor.height) / 2 * 0.5  # Colisión vertical
        
        # Solo colisiona si están cerca en AMBAS dimensiones (mismo piso)
        return distancia_x < radio_colision_x and distancia_y < radio_colision_y
    
    def iniciar_volteo(self):
        """Inicia la animación de volteo."""
        self.volteando = True
        self.tiempo_volteo = 0
    
    def actualizar_animacion(self, dt):
        """
        Actualiza la animación del personaje.
        
        Args:
            dt (float): Delta time (tiempo desde el último frame)
        """
        self.tiempo_animacion += dt
        
        tiempo_frame = self.TIEMPO_ENTRE_FRAMES / 2 if self.volteando else self.TIEMPO_ENTRE_FRAMES
        
        if self.tiempo_animacion >= tiempo_frame:
            self.frame_actual = (self.frame_actual + 1) % len(self.animacion_correr)
            self.actor.image = self.animacion_correr[self.frame_actual]
            self.tiempo_animacion = 0
    
    def resetear_animacion(self):
        """Resetea la animación al primer frame."""
        self.actor.image = self.animacion_correr[0]
        self.frame_actual = 0
        self.tiempo_animacion = 0
    
    def iniciar_ataque(self):
        """Inicia la animación de ataque."""
        if not self.atacando and len(self.animacion_atacar) > 0:
            self.atacando = True
            self.tiempo_ataque = 0
            self.frame_actual_atacar = 0
            self.tiempo_animacion_atacar = 0
            
            # Cancelar animación de daño si está activa
            if self.recibiendo_dano:
                self.detener_dano()
    
    def actualizar_animacion_ataque(self, dt):
        """
        Actualiza la animación de ataque.
        
        Args:
            dt (float): Delta time
        """
        if not self.atacando or len(self.animacion_atacar) == 0:
            return
        
        self.tiempo_ataque += dt
        self.tiempo_animacion_atacar += dt
        
        if self.tiempo_animacion_atacar >= self.TIEMPO_ENTRE_FRAMES_ATACAR:
            self.frame_actual_atacar = (self.frame_actual_atacar + 1) % len(self.animacion_atacar)
            self.actor.image = self.animacion_atacar[self.frame_actual_atacar]
            self.tiempo_animacion_atacar = 0
        
        # Terminar ataque después de la duración
        if self.tiempo_ataque >= self.duracion_ataque:
            self.atacando = False
            self.tiempo_ataque = 0
            self.resetear_animacion()
    
    def puede_mover(self):
        """
        Verifica si el personaje puede moverse.
        
        Returns:
            bool: True si puede moverse, False si está atacando o volteando
        """
        return not self.atacando and not self.volteando
    
    def iniciar_dano(self):
        """Inicia la animación de daño."""
        if len(self.animacion_dano) > 0:
            self.recibiendo_dano = True
            self.frame_actual_dano = 0
            self.tiempo_animacion_dano = 0
            self.tiempo_dano = 0
            
            # Cancelar otras animaciones
            self.atacando = False
            self.bailando = False
            self.volteando = False
    
    def actualizar_animacion_dano(self, dt):
        """
        Actualiza la animación de daño.
        
        Args:
            dt (float): Delta time
        """
        if not self.recibiendo_dano or len(self.animacion_dano) == 0:
            return
        
        self.tiempo_dano += dt
        self.tiempo_animacion_dano += dt
        
        # Detener la animación de daño después de 0.3 segundos
        if self.tiempo_dano >= 0.3:
            self.detener_dano()
            return
        
        if self.tiempo_animacion_dano >= self.TIEMPO_ENTRE_FRAMES_DANO:
            self.frame_actual_dano += 1
            
            # Si llegamos al final de la animación, reiniciar desde el inicio
            if self.frame_actual_dano >= len(self.animacion_dano):
                self.frame_actual_dano = 0
            
            self.actor.image = self.animacion_dano[self.frame_actual_dano]
            self.tiempo_animacion_dano = 0
    
    def detener_dano(self):
        """Detiene la animación de daño."""
        self.recibiendo_dano = False
        self.tiempo_dano = 0
        self.resetear_animacion()
    
    def iniciar_baile(self):
        """Inicia la animación de baile."""
        if not self.bailando and len(self.animacion_bailar) > 0:
            self.bailando = True
            self.frame_actual_bailar = 0
            self.tiempo_animacion_bailar = 0
            self.tiempo_quieto = 0
    
    def detener_baile(self):
        """Detiene la animación de baile."""
        self.bailando = False
        self.tiempo_quieto = 0
        self.resetear_animacion()
    
    def actualizar_animacion_baile(self, dt):
        """
        Actualiza la animación de baile.
        
        Args:
            dt (float): Delta time
        """
        if not self.bailando or len(self.animacion_bailar) == 0:
            return
        
        self.tiempo_animacion_bailar += dt
        
        if self.tiempo_animacion_bailar >= self.TIEMPO_ENTRE_FRAMES_BAILAR:
            self.frame_actual_bailar = (self.frame_actual_bailar + 1) % len(self.animacion_bailar)
            self.actor.image = self.animacion_bailar[self.frame_actual_bailar]
            self.tiempo_animacion_bailar = 0
    
    def actualizar_tiempo_quieto(self, dt):
        """
        Actualiza el tiempo que lleva quieto para determinar si debe bailar.
        
        Args:
            dt (float): Delta time
        """
        self.tiempo_quieto += dt
        
        # Si lleva suficiente tiempo quieto y no está bailando, inicia el baile
        if self.tiempo_quieto >= self.TIEMPO_PARA_BAILAR and not self.bailando:
            self.iniciar_baile()
    
    def actualizar_volteo(self, dt):
        """
        Actualiza el estado del volteo.
        
        Args:
            dt (float): Delta time
            
        Returns:
            bool: True si está volteando, False si terminó
        """
        if not self.volteando:
            return False
        
        self.tiempo_volteo += dt
        self.actualizar_animacion(dt)
        
        if self.tiempo_volteo >= self.DURACION_VOLTEO:
            self.mirando_derecha = not self.mirando_derecha
            self.volteando = False
            self.tiempo_volteo = 0
            self.resetear_animacion()
            return False
        
        return True
    
    def dibujar(self, screen):
        """
        Dibuja el personaje en la pantalla.
        
        Args:
            screen: Superficie de Pygame Zero donde dibujar
        """
        # Si está invulnerable y el parpadeo indica que no debe ser visible, no dibujar
        if self.invulnerable and not self.visible_parpadeo:
            return
        
        imagen_surface = self.actor._surf
        
        if not self.mirando_derecha:
            imagen_surface = pygame.transform.flip(imagen_surface, True, False)
        
        screen.blit(
            imagen_surface,
            (self.actor.x - self.actor.width//2, self.actor.y - self.actor.height//2)
        )
    
    def recibir_dano(self, cantidad, defensa=0, origen_x=None):
        """
        Recibe daño y reduce la vida.
        
        Args:
            cantidad (int): Cantidad de daño a recibir
            defensa (int): Defensa del personaje
            origen_x (float): Posición X del atacante para calcular retroceso
        """
        # Si está invulnerable, no recibe daño
        if self.invulnerable:
            return
        
        dano_real = max(1, cantidad - defensa)
        vida_antes = self.vida_actual
        self.vida_actual = max(0, self.vida_actual - dano_real)
        self.energia = self.vida_actual  # Sincronizar energia con vida_actual
        
        # Iniciar animación de daño
        self.iniciar_dano()
        
        # Activar invulnerabilidad temporal solo si tiene duración configurada (solo para jugador)
        if self.duracion_invulnerabilidad > 0:
            self.invulnerable = True
            self.tiempo_invulnerabilidad = 0
        else:
            # Si es un enemigo (sin invulnerabilidad), activar aturdimiento
            self.aturdido = True
            self.tiempo_aturdimiento = 0
        
        # Aplicar retroceso si se proporcionó la posición del atacante
        # SOLO modificar X, nunca Y
        if origen_x is not None:
            # Guardar Y antes del retroceso
            y_original = self.actor.y
            
            # Mayor retroceso para el jugador, mayor también para enemigos cuando son golpeados
            fuerza_retroceso = 40 if self.duracion_invulnerabilidad > 0 else 30
            if self.actor.x < origen_x:
                # Retroceder a la izquierda
                self.actor.x -= fuerza_retroceso
            else:
                # Retroceder a la derecha
                self.actor.x += fuerza_retroceso
            
            # Asegurar que Y no cambió
            self.actor.y = y_original
        
        if self.vida_actual <= 0:
            self.esta_vivo = False
            self.vivo = False
        
        # DEBUG: Imprimir daño recibido DESPUÉS de actualizar estado
        print(f"💥 Daño: {dano_real} | Vida: {vida_antes} -> {self.vida_actual} | Vivo: {self.esta_vivo}")
    
    def actualizar_invulnerabilidad(self, dt):
        """
        Actualiza el estado de invulnerabilidad y el efecto de parpadeo.
        
        Args:
            dt (float): Delta time
        """
        if self.invulnerable:
            self.tiempo_invulnerabilidad += dt
            self.tiempo_parpadeo += dt
            
            # Parpadear cada 0.1 segundos
            if self.tiempo_parpadeo >= 0.1:
                self.visible_parpadeo = not self.visible_parpadeo
                self.tiempo_parpadeo = 0
            
            # Desactivar invulnerabilidad después del tiempo establecido
            if self.tiempo_invulnerabilidad >= self.duracion_invulnerabilidad:
                self.invulnerable = False
                self.visible_parpadeo = True
                self.tiempo_invulnerabilidad = 0
    
    def actualizar_aturdimiento(self, dt):
        """
        Actualiza el estado de aturdimiento.
        
        Args:
            dt (float): Delta time
        """
        if self.aturdido:
            self.tiempo_aturdimiento += dt
            
            # Desactivar aturdimiento después del tiempo establecido
            if self.tiempo_aturdimiento >= self.duracion_aturdimiento:
                self.aturdido = False
                self.tiempo_aturdimiento = 0
    
    def curar(self, cantidad):
        """
        Restaura energía al personaje.
        
        Args:
            cantidad (int): Cantidad de energía a restaurar
        """
        self.energia += cantidad
        if self.energia > 100:
            self.energia = 100
        if self.energia > 0:
            self.vivo = True
    
    def ganar_puntos(self, cantidad):
        """
        Aumenta los puntos del personaje.
        
        Args:
            cantidad (int): Cantidad de puntos a ganar
        """
        self.puntos += cantidad
    
    def esta_vivo(self):
        """
        Verifica si el personaje está vivo.
        
        Returns:
            bool: True si está vivo, False si no
        """
        return self.vivo and self.energia > 0
