"""
Módulo específico para el personaje Don Lucho.
"""

from .base import Personaje


class DonLucho(Personaje):
    """
    Clase específica para el personaje Don Lucho.
    Hereda de Personaje y define sus animaciones específicas.
    """
    
    def __init__(self, x, y, velocidad=5):
        """
        Inicializa a Don Lucho.
        
        Args:
            x (int): Posición inicial en X
            y (int): Posición inicial en Y
            velocidad (int): Velocidad de movimiento
        """
        # Llamar al constructor de la clase padre
        super().__init__('don_lucho/donlucho_01.png', x, y, velocidad)
        
        # Definir las animaciones específicas de Don Lucho
        self.animacion_correr = [
            'don_lucho/donlucho_01.png',
            'don_lucho/donlucho_02.png',
            'don_lucho/donlucho_03.png',
            'don_lucho/donlucho_04.png',
            'don_lucho/donlucho_05.png'
        ]
        
        # Animación de ataque
        self.animacion_atacar = [
            'don_lucho/donlucho_20.png', 
            'don_lucho/donlucho_21.png',
            'don_lucho/donlucho_22.png',
            'don_lucho/donlucho_23.png'
        ]
        
        # Animación de baile
        self.animacion_bailar = [
            'don_lucho/donlucho_40.png',
            'don_lucho/donlucho_41.png',
            'don_lucho/donlucho_42.png',
            'don_lucho/donlucho_43.png',
            'don_lucho/donlucho_44.png',
            'don_lucho/donlucho_45.png',
            'don_lucho/donlucho_46.png',
            'don_lucho/donlucho_47.png',
            'don_lucho/donlucho_48.png',
            'don_lucho/donlucho_49.png',
            'don_lucho/donlucho_50.png',
            'don_lucho/donlucho_51.png'
        ]
        
        # Animación de daño (cuando es golpeado)
        self.animacion_dano = [
            'don_lucho/donlucho_60.png',
            'don_lucho/donlucho_62.png',
            'don_lucho/donlucho_63.png',
            'don_lucho/donlucho_64.png',
            'don_lucho/donlucho_65.png'
        ]
        
        # Características específicas de Don Lucho
        self.nombre = "Don Lucho"
        self.tipo = "protagonista"
        self.fuerza = 100  # Aumentado de 10 para derrotar al jefe
        self.dano = 20  # Daño de ataque base (aumentado de 10)
        self.defensa = 5
        
        # Factor de escala para sprites de daño (son más pequeños)
        self.escala_dano = 1.5
        
        # Sistema de mejoras progresivas
        self.enemigos_derrotados = 0
        self.velocidad_base = velocidad
        self.dano_base = 10
        self.mejoras_por_kill = 5  # Cada 5 kills, mejora stats
    
    def actualizar_animacion_dano(self, dt):
        """
        Actualiza la animación de daño con escalado.
        
        Args:
            dt (float): Delta time
        """
        if not self.recibiendo_dano or len(self.animacion_dano) == 0:
            return
        
        self.tiempo_dano += dt
        self.tiempo_animacion_dano += dt
        
        if self.tiempo_animacion_dano >= self.TIEMPO_ENTRE_FRAMES_DANO:
            self.frame_actual_dano += 1
            
            # Si llegamos al final de la animación, reiniciar desde el inicio
            if self.frame_actual_dano >= len(self.animacion_dano):
                self.frame_actual_dano = 0
            
            # Cargar y escalar la imagen manteniendo la posición
            import pygame
            from pgzero import loaders
            
            # Cargar la imagen original
            imagen_path = self.animacion_dano[self.frame_actual_dano]
            superficie_original = loaders.images.load(imagen_path)
            
            # Escalar la imagen
            nuevo_ancho = int(superficie_original.get_width() * self.escala_dano)
            nuevo_alto = int(superficie_original.get_height() * self.escala_dano)
            superficie_escalada = pygame.transform.smoothscale(superficie_original, (nuevo_ancho, nuevo_alto))
            
            # Actualizar el actor con la superficie escalada
            self.actor._surf = superficie_escalada
            self.actor._orig_surf = superficie_escalada
            
            # Mantener la posición Y fija
            #self.actor.y = 450
            
            self.tiempo_animacion_dano = 0
    
    def atacar(self):
        """
        Realiza un ataque. Puede ser sobrescrito por subclases.
        
        Returns:
            int: Daño del ataque
        """
        return self.fuerza
    
    def defender(self, daño_recibido):
        """
        Reduce el daño recibido según la defensa.
        
        Args:
            daño_recibido (int): Daño original
            
        Returns:
            int: Daño final después de la defensa
        """
        daño_final = max(1, daño_recibido - self.defensa)
        return daño_final
    
    def registrar_kill(self):
        """
        Registra un enemigo derrotado y mejora stats si es necesario.
        """
        self.enemigos_derrotados += 1
        print(f"⚔️ Kill registrado! Total: {self.enemigos_derrotados}")
        
        # Cada cierto número de kills, mejorar stats
        if self.enemigos_derrotados % self.mejoras_por_kill == 0:
            self.mejorar_stats()
            print(f"✨ ¡MEJORA ACTIVADA! Kills: {self.enemigos_derrotados}")
    
    def mejorar_stats(self):
        """
        Mejora las estadísticas de Don Lucho.
        """
        # Aumentar velocidad (máximo 2x la velocidad base)
        if self.velocidad < self.velocidad_base * 2:
            self.velocidad += 0.5
            print(f"¡Velocidad aumentada! Nueva velocidad: {self.velocidad}")
        
        # Aumentar daño (sin límite)
        self.dano += 2
        print(f"¡Daño aumentado! Nuevo daño: {self.dano}")
        
        # Mensaje de nivel up
        nivel = self.enemigos_derrotados // self.mejoras_por_kill
        print(f"🎉 ¡NIVEL {nivel}! Enemigos derrotados: {self.enemigos_derrotados}")
    
    def obtener_nivel(self):
        """
        Obtiene el nivel actual basado en enemigos derrotados.
        
        Returns:
            int: Nivel actual
        """
        return self.enemigos_derrotados // self.mejoras_por_kill
