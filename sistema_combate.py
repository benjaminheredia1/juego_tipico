"""
Módulo para el sistema de combate.
Maneja las colisiones, ataques y daño entre personajes.
"""

import pygame
from audio_config import inicializar_audio


class SistemaCombate:
    """
    Clase que maneja la lógica de combate del juego.
    """
    
    def __init__(self):
        """Inicializa el sistema de combate."""
        self.enemigos_golpeados = set()  # Conjunto de enemigos ya golpeados en este ataque
        
        # Inicializar audio si no está inicializado
        if not pygame.mixer.get_init():
            if not inicializar_audio(frequency=44100):
                print("⚠️ No se pudo inicializar audio para sonidos de combate")
        
        # Cargar sonido de golpe
        try:
            self.sonido_golpe = pygame.mixer.Sound('/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/songs/golpe.mp3')
            self.sonido_golpe.set_volume(0.5)  # Volumen al 50%
        except Exception as e:
            print(f"Error al cargar sonido de golpe: {e}")
            self.sonido_golpe = None
    
    def verificar_ataque_jugador(self, jugador, enemigos):
        """
        Verifica si el ataque del jugador golpea a enemigos.
        
        Args:
            jugador: Personaje del jugador
            enemigos: Lista de enemigos
            
        Returns:
            bool: True si golpeó a algún enemigo
        """
        if not jugador.atacando:
            self.enemigos_golpeados.clear()
            return False
        
        hubo_golpe = False
        
        # Golpear a TODOS los enemigos en rango (ataque en área)
        for enemigo in enemigos:
            if not enemigo.esta_vivo:
                continue
            
            # Si ya fue golpeado en este ataque, no volver a golpearlo
            if enemigo in self.enemigos_golpeados:
                continue
            
            # Verificar si el enemigo está en rango del ataque (más amplio)
            distancia_x = abs(jugador.actor.x - enemigo.actor.x)
            distancia_y = abs(jugador.actor.y - enemigo.actor.y)
            
            # Debe estar cerca en X y también en Y (para evitar golpes a través de pisos)
            # Aumentamos la tolerancia vertical para compensar diferencias de anclaje de sprites
            if distancia_x <= 180 and distancia_y <= 200:  # Rango del jugador (mayor que enemigos)
                # Verificar que esté mirando hacia el enemigo
                # Permitir golpear si el jugador está muy cerca en X aunque no mire exactamente
                if distancia_x <= 30:
                    mirando_correcto = True
                else:
                    mirando_correcto = (
                        (jugador.mirando_derecha and enemigo.actor.x > jugador.actor.x) or
                        (not jugador.mirando_derecha and enemigo.actor.x < jugador.actor.x)
                    )
                
                if mirando_correcto:
                    # Guardar estado anterior para detectar muerte
                    estaba_vivo = enemigo.esta_vivo
                    vida_antes_golpe = enemigo.vida_actual
                    
                    print(f"⚔️ GOLPE! Enemigo vida: {vida_antes_golpe}, Invulnerable: {enemigo.invulnerable}, Daño jugador: {jugador.dano}, Defensa enemigo: {enemigo.defensa}, Distancia X: {distancia_x}, Distancia Y: {distancia_y}")
                    
                    enemigo.recibir_dano(jugador.dano, enemigo.defensa, origen_x=jugador.actor.x)
                    
                    # Verificar si el daño se aplicó
                    vida_despues_golpe = enemigo.vida_actual
                    print(f"💥 Vida después del golpe: {vida_despues_golpe} (cambio: {vida_antes_golpe - vida_despues_golpe})")
                    
                    self.enemigos_golpeados.add(enemigo)
                    hubo_golpe = True
                    
                    # Si el enemigo murió en este golpe, registrar kill
                    if estaba_vivo and not enemigo.esta_vivo:
                        print(f"💀 Enemigo eliminado! Vida antes: {vida_antes_golpe}, después: {enemigo.vida_actual}")
                        jugador.registrar_kill()
                    
                    # Reproducir sonido de golpe
                    if self.sonido_golpe:
                        self.sonido_golpe.play()
                    
                    # NO hacer break - continuar golpeando a todos en rango
        
        return hubo_golpe
    
    @staticmethod
    def actualizar_enemigos(enemigos, jugador, dt, nivel_ancho, nivel_alto):
        """
        Actualiza el comportamiento de todos los enemigos.
        
        Args:
            enemigos (list): Lista de enemigos
            jugador: Personaje del jugador
            dt (float): Delta time
            nivel_ancho (int): Ancho del nivel
            nivel_alto (int): Alto del nivel
            
        Returns:
            bool: True si algún enemigo golpeó al jugador
        """
        hubo_golpe = False
        
        for i, enemigo in enumerate(enemigos):
            if enemigo.esta_vivo:
                # Actualizar invulnerabilidad (IMPORTANTE para que los enemigos puedan ser golpeados)
                enemigo.actualizar_invulnerabilidad(dt)
                
                # Actualizar aturdimiento
                enemigo.actualizar_aturdimiento(dt)
                
                # Actualizar animación de daño
                enemigo.actualizar_animacion_dano(dt)
                
                # Actualizar cooldown de ataque
                enemigo.actualizar_cooldown_ataque(dt)
                
                # Actualizar proyectiles si el enemigo los tiene (Engrapadora, EnemigoDistancia)
                if hasattr(enemigo, 'actualizar_proyectiles'):
                    enemigo.actualizar_proyectiles(dt)
                    # Verificar colisión de proyectiles con jugador
                    if hasattr(enemigo, 'verificar_colision_proyectil'):
                        if enemigo.verificar_colision_proyectil(jugador):
                            hubo_golpe = True
                
                # Actualizar vuelo si es engrapadora
                if hasattr(enemigo, 'actualizar_vuelo'):
                    enemigo.actualizar_vuelo(dt)
                
                # Solo colisionar con el jugador, NO con otros enemigos (para evitar bugeos)
                colisiones = [jugador]
                
                # Perseguir al jugador (con colisiones solo contra jugador)
                enemigo.perseguir_jugador_con_colisiones(jugador, nivel_ancho, nivel_alto, colisiones)
                
                # Intentar atacar al jugador
                if enemigo.atacar_jugador(jugador):
                    hubo_golpe = True
        
        return hubo_golpe
