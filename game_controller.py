"""
Controlador principal del juego.
Maneja la lógica del juego y la interacción con los personajes.
"""

from personajes import DonLucho
from niveles import Nivel1, Nivel2, Nivel3
from pgzero.builtins import keyboard
from hud import HUD
from sistema_combate import SistemaCombate
from gestor_enemigos import GestorEnemigos
from gestor_enemigos_nivel_2 import GestorEnemigosNivel2
from camara import Camara
from musica_juego import MusicaJuego
from power_ups import GestorPowerUps
from sistema_oleadas import GestorOleadas

from config import VELOCIDAD_DON_LUCHO

class ControladorJuego:
    """
    Clase que controla el flujo del juego y la interacción con el personaje.
    """
    
    def __init__(self):
        """Inicializa el controlador del juego."""
        self.pantalla_ancho = 900
        self.pantalla_alto = 600
        
    
        self.nivel_actual = Nivel1()
        
      
        if isinstance(self.nivel_actual, Nivel2):
            # Spawn en el sótano (inicio normal del Nivel 2)
            self.donlucho = DonLucho(self.nivel_actual.nivel_ancho // 2, 20200, velocidad=VELOCIDAD_DON_LUCHO)
        elif isinstance(self.nivel_actual, Nivel3):
            # Usar la posición de spawn del nivel 3
            spawn_x, spawn_y = self.nivel_actual.obtener_posicion_spawn()
            self.donlucho = DonLucho(spawn_x, spawn_y, velocidad=VELOCIDAD_DON_LUCHO)
            print(f"🎮 DEBUG: Don Lucho spawneado en Nivel 3 - posición: ({spawn_x}, {spawn_y})")
        else:
            self.donlucho = DonLucho(250, 450, velocidad=VELOCIDAD_DON_LUCHO)
        
        self.hud = HUD()
        self.combate = SistemaCombate()
        
        if isinstance(self.nivel_actual, Nivel2):
            self.gestor_enemigos = GestorEnemigosNivel2()
        else:
            self.gestor_enemigos = GestorEnemigos()
        
        self.camara = Camara(
            self.nivel_actual.nivel_ancho,
            self.nivel_actual.nivel_alto,
            self.pantalla_ancho,
            self.pantalla_alto
        )
        
        self.camara.actualizar(self.donlucho.actor.x, self.donlucho.actor.y)
        self.musica = MusicaJuego()
        self.gestor_power_ups = GestorPowerUps()
        
        if isinstance(self.nivel_actual, Nivel1):
            self.gestor_oleadas = GestorOleadas(self.nivel_actual.nivel_ancho)
        else:
            self.gestor_oleadas = None
        
        if isinstance(self.nivel_actual, Nivel2):
            self.gestor_enemigos.crear_enemigos_nivel_2(self.nivel_actual.nivel_ancho)
        elif isinstance(self.nivel_actual, Nivel3):
            # En nivel 3, los enemigos se generan en las salas
            # El jefe se spawnea cuando entras a su sala
            print("🎮 Nivel 3: Sistema de jefe activado")
        else:
            self.gestor_enemigos.crear_enemigos_nivel_1()
        
        self.musica.iniciar_musica()
        
        # Estado de victoria
        self.juego_ganado = False
        self.tiempo_victoria = 0
    
    def manejar_entrada(self):
        """
        Maneja la entrada del teclado para mover al personaje y atacar.
        
        Returns:
            bool: True si el personaje se movió, False si no
        """
        # Manejar ataque con tecla E
        if keyboard.e:
            self.donlucho.iniciar_ataque()
        
        # Solo permitir movimiento si no está atacando o volteando
        if not self.donlucho.puede_mover():
            return False
        
        dx, dy = 0, 0
        se_esta_moviendo = False
        
        if keyboard.left or keyboard.a:
            dx -= self.donlucho.velocidad
            se_esta_moviendo = True
        elif keyboard.right or keyboard.d:
            dx += self.donlucho.velocidad
            se_esta_moviendo = True
        
        # Verificar si está en una escalera y presiona S (bajar)
        if isinstance(self.nivel_actual, Nivel2) and keyboard.s:
            escalera = self.nivel_actual.verificar_escalera(self.donlucho)
            if escalera:
                # Bajar al siguiente piso usando y_destino
                nueva_y = escalera.get('y_destino', 20200)
                self.donlucho.actor.y = nueva_y
                print(f"🪜 Bajando al piso {escalera['piso_destino']} (Y={nueva_y})")
                se_esta_moviendo = True
            else:
                # Debug: mostrar posición cuando se presiona S
                print(f"❌ No en escalera. Posición: X={self.donlucho.actor.x}, Y={self.donlucho.actor.y}")
        
        # Verificar si está al final del Nivel 1 y presiona ESPACIO para ir al Nivel 2
        if isinstance(self.nivel_actual, Nivel1) and keyboard.space:
            # Verificar si está cerca del final del nivel (últimos 500 píxeles)
            if self.donlucho.actor.x >= self.nivel_actual.nivel_ancho - 500:
                print("🏰 ¡Entrando al Nivel 2 - La Torre!")
                self.cambiar_a_nivel_2()
                return True
        
        # Verificar si está en la puerta al nivel 3 y presiona F
        if isinstance(self.nivel_actual, Nivel2) and keyboard.f:
            if self.nivel_actual.verificar_puerta_nivel_3(self.donlucho):
                print("🚪 ¡Entrando al Nivel 3!")
                self.cambiar_a_nivel_3()
                return True
        
        if se_esta_moviendo:
            # DEBUG: Imprimir info de movimiento en nivel 3
            if isinstance(self.nivel_actual, Nivel3) and not hasattr(self, '_debug_movimiento_mostrado'):
                print(f"🚶 DEBUG Movimiento: dx={dx}, dy={dy}, nivel={self.nivel_actual.nivel_ancho}x{self.nivel_actual.nivel_alto}")
                print(f"🚶 Posición antes: ({self.donlucho.actor.x}, {self.donlucho.actor.y})")
                self._debug_movimiento_mostrado = True
            
            # Pasar las dimensiones del nivel y los enemigos para colisiones
            # Evitar retroceso al colisionar con enemigos para que el jugador no quede bloqueado
            self.donlucho.mover(
                dx, dy, 
                self.nivel_actual.nivel_ancho, 
                self.nivel_actual.nivel_alto,
                colisiones=self.gestor_enemigos.obtener_enemigos(),
                retroceso_colision=False  # No retroceder al colisionar con enemigos
            )
            
            # DEBUG: Imprimir posición después
            if isinstance(self.nivel_actual, Nivel3) and hasattr(self, '_debug_movimiento_mostrado') and self._debug_movimiento_mostrado:
                print(f"🚶 Posición después: ({self.donlucho.actor.x}, {self.donlucho.actor.y})")
                self._debug_movimiento_mostrado = False  # Reset para próximo movimiento
            # Si se está moviendo, detener el baile y resetear tiempo quieto
            if self.donlucho.bailando:
                self.donlucho.detener_baile()
            else:
                self.donlucho.tiempo_quieto = 0
        
        return se_esta_moviendo
    
    def actualizar(self, dt):
        """
        Actualiza la lógica del juego.
        
        Args:
            dt (float): Delta time
        """
        # DEBUG: Verificar posición Y del jugador al inicio
        y_inicio = self.donlucho.actor.y
        
        # Actualizar sistema de música
        self.musica.actualizar(dt)
        
        # Actualizar invulnerabilidad de Don Lucho
        self.donlucho.actualizar_invulnerabilidad(dt)
        
        # Actualizar el nivel actual
        self.nivel_actual.actualizar(dt)
        
        # Actualizar sistema de oleadas (solo Nivel 1)
        if self.gestor_oleadas:
            self.gestor_oleadas.actualizar(dt, self.gestor_enemigos.obtener_enemigos(), self.donlucho.actor.x)
            # Actualizar sistema de spawn de enemigos (pausar durante oleadas)
            self.gestor_enemigos.actualizar_spawn(dt, self.donlucho.actor.x, self.gestor_oleadas.en_oleada)
        else:
            # Nivel 2 - actualizar spawn basado en posición Y del jugador
            if isinstance(self.nivel_actual, Nivel2):
                self.gestor_enemigos.actualizar_spawn(dt, self.donlucho.actor.y)
        
        # Actualizar jefe si existe (Nivel 1 y Nivel 2)
        if self.gestor_enemigos.jefe and self.gestor_enemigos.jefe.esta_vivo:
            self.gestor_enemigos.jefe.actualizar(
                dt,
                self.donlucho,
                self.nivel_actual.nivel_ancho,
                self.nivel_actual.nivel_alto
            )
            # Verificar colisiones de proyectiles del jefe
            if self.gestor_enemigos.jefe.verificar_colision_proyectiles(self.donlucho):
                self.musica.evento_combate()
        
        # Verificar si el jefe de Nivel 1 murió (mostrar mensaje para ir al final)
        if isinstance(self.nivel_actual, Nivel1) and self.gestor_enemigos.jefe and not self.gestor_enemigos.jefe.esta_vivo:
            if not hasattr(self, '_jefe_nivel_1_derrotado'):
                self._jefe_nivel_1_derrotado = True
                print("🎉 ¡Has derrotado al Jefe del Nivel 1!")
                print("🏰 ¡Ve al final del nivel y presiona ESPACIO para ir al Nivel 2!")
        
        # Verificar si el jefe de Nivel 2 murió (mostrar puerta a Nivel 3)
        if isinstance(self.nivel_actual, Nivel2) and self.gestor_enemigos.jefe and not self.gestor_enemigos.jefe.esta_vivo:
            if not hasattr(self, '_jefe_nivel_2_derrotado'):
                self._jefe_nivel_2_derrotado = True
                print("🎉 ¡Has derrotado al Jefe del Nivel 2!")
                print("🚪 ¡Aparece una puerta brillante en la azotea! Presiona F para entrar al Nivel 3...")
                # Activar la puerta al nivel 3 en la azotea (último piso - Y más bajo)
                if self.nivel_actual.puerta_nivel_3 is None:
                    # Crear la puerta en la azotea (Y=3400)
                    self.nivel_actual.puerta_nivel_3 = {
                        'x': self.nivel_actual.nivel_ancho // 2,
                        'y': 3400,  # Azotea (último piso)
                        'ancho': 200,
                        'alto': 300,
                        'color': (10, 10, 10),  # Negro
                        'brillo': (100, 200, 255)  # Azul brillante
                    }
                    print(f"🚪 ¡Puerta brillante creada en la azotea! X={self.nivel_actual.nivel_ancho // 2}, Y=3400")
        
        # Actualizar enemigos usando el sistema de combate
        enemigos_a_actualizar = self.gestor_enemigos.obtener_enemigos()
        if self.gestor_enemigos.jefe and self.gestor_enemigos.jefe.esta_vivo:
            enemigos_a_actualizar = enemigos_a_actualizar + [self.gestor_enemigos.jefe]
        
        hubo_golpe_enemigo = self.combate.actualizar_enemigos(
            enemigos_a_actualizar,
            self.donlucho,
            dt,
            self.nivel_actual.nivel_ancho,
            self.nivel_actual.nivel_alto
        )
        
        # Si un enemigo golpeó al jugador, acelerar música
        if hubo_golpe_enemigo:
            self.musica.evento_combate()
        
        # Verificar colisiones de ataque de Don Lucho
        objetivos = self.gestor_enemigos.obtener_enemigos()[:]
        if self.gestor_enemigos.jefe and self.gestor_enemigos.jefe.esta_vivo:
            objetivos.append(self.gestor_enemigos.jefe)
        
        # Agregar jefe del nivel 3 si existe
        if isinstance(self.nivel_actual, Nivel3) and self.nivel_actual.jefe and self.nivel_actual.jefe.esta_vivo:
            objetivos.append(self.nivel_actual.jefe)
            
            # Agregar fantasmas del jefe como objetivos
            for fantasma in self.nivel_actual.jefe.fantasmas:
                if fantasma.esta_vivo and fantasma.activo:
                    objetivos.append(fantasma)
        
        hubo_golpe_jugador = self.combate.verificar_ataque_jugador(
            self.donlucho,
            objetivos
        )
        
        # Si el jugador golpeó a un enemigo, acelerar música
        if hubo_golpe_jugador:
            self.musica.evento_combate()
        
        # Eliminar enemigos muertos y spawnear power-ups
        enemigos_vivos = self.gestor_enemigos.obtener_enemigos()
        for enemigo in enemigos_vivos[:]:  # Copiar la lista para poder modificarla
            if not enemigo.esta_vivo:
                # Posibilidad de drop de power-up
                self.gestor_power_ups.enemigo_derrotado(enemigo.actor.x, enemigo.actor.y)
                self.gestor_enemigos.eliminar_enemigo(enemigo)
        
        # Actualizar sistema de power-ups
        self.gestor_power_ups.actualizar(dt, self.donlucho)
        
        # Verificar recompensa de oleada (solo Nivel 1)
        if self.gestor_oleadas:
            recompensa = self.gestor_oleadas.obtener_recompensa()
            if recompensa:
                # Spawnear power-up en la posición del jugador
                self.gestor_power_ups.spawn_power_up(self.donlucho.actor.x + 100, self.donlucho.actor.y, recompensa)
        
        # Si está recibiendo daño, solo actualizar la animación de daño
        if self.donlucho.recibiendo_dano:
            self.donlucho.actualizar_animacion_dano(dt)
            # Terminar animación de daño al terminar invulnerabilidad
            if not self.donlucho.invulnerable:
                self.donlucho.detener_dano()
            return
        
        # Si está volteando, solo actualizar el volteo
        if self.donlucho.actualizar_volteo(dt):
            return
        
        # Si está atacando, solo actualizar la animación de ataque
        if self.donlucho.atacando:
            self.donlucho.actualizar_animacion_ataque(dt)
            return
        
        # Manejar entrada y movimiento (esto puede interrumpir el baile)
        se_esta_moviendo = self.manejar_entrada()
        
        # Si está bailando y no se está moviendo, actualizar animación de baile
        if self.donlucho.bailando and not se_esta_moviendo:
            self.donlucho.actualizar_animacion_baile(dt)
        elif se_esta_moviendo:
            # Si se está moviendo, actualizar animación de correr
            self.donlucho.actualizar_animacion(dt)
        else:
            # Si no se está moviendo, actualizar el tiempo quieto para el baile
            # (deshabilitado en nivel 3 para evitar problemas de movimiento)
            if not isinstance(self.nivel_actual, Nivel3):
                self.donlucho.actualizar_tiempo_quieto(dt)
            if not self.donlucho.bailando:
                self.donlucho.resetear_animacion()
        
        # Verificaciones específicas del Nivel 3
        if isinstance(self.nivel_actual, Nivel3):
            # Verificar trampas
            dano_trampa = self.nivel_actual.verificar_trampa(self.donlucho.actor.x, self.donlucho.actor.y)
            if dano_trampa > 0:
                self.donlucho.recibir_dano(dano_trampa, 0)
            
            # Verificar checkpoints
            self.nivel_actual.verificar_checkpoint(self.donlucho.actor.x, self.donlucho.actor.y)
            
            # Verificar sala del tesoro
            if self.nivel_actual.verificar_sala_tesoro(self.donlucho.actor.x, self.donlucho.actor.y):
                # Dar power-ups o vida
                self.gestor_power_ups.spawn_power_up(self.donlucho.actor.x + 100, self.donlucho.actor.y, 'vida')
                self.gestor_power_ups.spawn_power_up(self.donlucho.actor.x - 100, self.donlucho.actor.y, 'ataque')
            
            # Verificar sala del jefe
            if self.nivel_actual.verificar_sala_jefe(self.donlucho.actor.x, self.donlucho.actor.y):
                # El jefe se spawneó en verificar_sala_jefe
                if not hasattr(self, '_mensaje_jefe_mostrado'):
                    print("⚔️ ¡Has entrado a la sala del jefe! ¡Prepárate para la batalla!")
                    # Cambiar a música épica de batalla
                    self.musica.cambiar_cancion_especifica('batalla_jefe.mp3')
                    self._mensaje_jefe_mostrado = True
            
            # Actualizar jefe del nivel 3 si existe
            if self.nivel_actual.jefe and self.nivel_actual.jefe.esta_vivo:
                self.nivel_actual.jefe.actualizar(
                    dt,
                    self.donlucho,
                    self.nivel_actual.nivel_ancho,
                    self.nivel_actual.nivel_alto
                )
                
                # Verificar colisiones de sellos y fantasmas
                if self.nivel_actual.jefe.verificar_colisiones(self.donlucho):
                    self.musica.evento_combate()
            
            # Verificar si el jefe murió (victoria)
            if self.nivel_actual.jefe and not self.nivel_actual.jefe.esta_vivo and not self.juego_ganado:
                self.juego_ganado = True
                self.tiempo_victoria = 0
                # Música épica de victoria - acelerar la música actual
                self.musica.acelerar_musica()
                print("🎉 ¡VICTORIA! ¡Has derrotado al Burócrata Supremo!")
        
        # DEBUG: Verificar si Y cambió durante el frame
        y_final = self.donlucho.actor.y
        if abs(y_final - y_inicio) > 0.1:
            print(f"⚠️ DEBUG: Y cambió durante el frame! Inicio={y_inicio}, Final={y_final}, Diferencia={y_final - y_inicio}")
    
    def manejar_click(self, pos, button):
        """
        Maneja los clics del mouse.
        
        Args:
            pos (tuple): Posición del mouse (x, y)
            button (int): Botón del mouse
        """
        if button == 1:
            self.donlucho.iniciar_volteo()
    
    def cambiar_a_nivel_2(self):
        """Cambia al nivel 2."""
        print("🎮 Cambiando al Nivel 2 - La Torre...")
        
        # Crear nuevo nivel
        self.nivel_actual = Nivel2()
        
        # Posición de spawn en el nivel 2 (en el sótano)
        spawn_x = self.nivel_actual.nivel_ancho // 2
        spawn_y = 20200  # En el fondo de la torre
        
        # Mover a Don Lucho a la posición de spawn
        self.donlucho.actor.x = spawn_x
        self.donlucho.actor.y = spawn_y
        
        # Restaurar vida completa (100 es el valor inicial de Don Lucho)
        self.donlucho.vida_actual = 100
        self.donlucho.energia = 100
        self.donlucho.esta_vivo = True
        
        # Crear nuevo gestor de enemigos para nivel 2
        self.gestor_enemigos = GestorEnemigosNivel2()
        self.gestor_enemigos.crear_enemigos_nivel_2(self.nivel_actual.nivel_ancho)
        
        # Desactivar oleadas (solo en nivel 1)
        self.gestor_oleadas = None
        
        # Actualizar cámara
        self.camara = Camara(
            self.nivel_actual.nivel_ancho,
            self.nivel_actual.nivel_alto,
            self.pantalla_ancho,
            self.pantalla_alto
        )
        self.camara.actualizar(self.donlucho.actor.x, self.donlucho.actor.y)
        
        # Limpiar power-ups
        self.gestor_power_ups = GestorPowerUps()
        
        # Reiniciar música
        self.musica.musica_iniciada = False  # Reset flag para reiniciar
        self.musica.iniciar_musica()
        
        print(f"✅ Nivel 2 cargado. Spawn: ({spawn_x}, {spawn_y})")
    
    def cambiar_a_nivel_3(self):
        """Cambia al nivel 3."""
        print("🎮 Cambiando al Nivel 3 - El Laberinto Oscuro...")
        
        # Crear nuevo nivel
        self.nivel_actual = Nivel3()
        
        # Obtener posición de spawn del nivel 3
        spawn_x, spawn_y = self.nivel_actual.obtener_posicion_spawn()
        
        # Mover a Don Lucho a la posición de spawn
        self.donlucho.actor.x = spawn_x
        self.donlucho.actor.y = spawn_y
        
        # Restaurar vida completa (100 es el valor inicial de Don Lucho)
        self.donlucho.vida_actual = 100
        self.donlucho.energia = 100
        self.donlucho.esta_vivo = True
        
        # Crear nuevo gestor de enemigos vacío (Nivel 3 usa su propio sistema de jefe)
        self.gestor_enemigos = GestorEnemigosNivel2()
        # No crear enemigos porque el nivel 3 tiene su propio jefe
        
        # Desactivar oleadas
        self.gestor_oleadas = None
        
        # Actualizar cámara
        self.camara = Camara(
            self.nivel_actual.nivel_ancho,
            self.nivel_actual.nivel_alto,
            self.pantalla_ancho,
            self.pantalla_alto
        )
        self.camara.actualizar(self.donlucho.actor.x, self.donlucho.actor.y)
        
        # Limpiar power-ups
        self.gestor_power_ups = GestorPowerUps()
        
        # Reiniciar música
        self.musica.musica_iniciada = False  # Reset flag para reiniciar
        self.musica.iniciar_musica()
        
        print(f"✅ Nivel 3 cargado. Spawn: ({spawn_x}, {spawn_y})")
    
    def dibujar(self, screen):
        """
        Dibuja todo el juego.
        
        Args:
            screen: Superficie de Pygame Zero
        """
        import random
        import pygame
        import math
        
        screen.clear()
        
        # EFECTOS ÉPICOS DEL JEFE FINAL
        offset_x = 0
        offset_y = 0
        
        if isinstance(self.nivel_actual, Nivel3) and self.nivel_actual.jefe and self.nivel_actual.jefe.esta_vivo:
            # Temblor constante durante la batalla
            tiempo = pygame.time.get_ticks() / 1000.0
            
            # Temblor base del jefe
            intensidad_jefe = self.nivel_actual.jefe.obtener_temblor()
            
            # Temblor constante épico (siempre activo durante la batalla)
            temblor_epico = int(5 * abs(math.sin(tiempo * 10)))
            
            # Combinar temblores
            intensidad_total = intensidad_jefe + temblor_epico
            
            if intensidad_total > 0:
                offset_x = random.randint(-intensidad_total, intensidad_total)
                offset_y = random.randint(-intensidad_total, intensidad_total)
        
        # Actualizar la cámara para seguir al jugador
        self.camara.actualizar(self.donlucho.actor.x + offset_x, self.donlucho.actor.y + offset_y)
        
        # DEBUG: Mostrar info de cámara y personaje en nivel 3
        if isinstance(self.nivel_actual, Nivel3) and not hasattr(self, '_debug_camara_mostrado'):
            print(f"📷 DEBUG Cámara: pos=({self.camara.x}, {self.camara.y})")
            print(f"📷 DEBUG Personaje: pos=({self.donlucho.actor.x}, {self.donlucho.actor.y})")
            print(f"📷 DEBUG Pantalla: {self.pantalla_ancho}x{self.pantalla_alto}")
            self._debug_camara_mostrado = True
        
        # Dibujar el nivel (fondo) con desplazamiento de cámara
        self.nivel_actual.dibujar(screen, self.camara.x, self.camara.y)
        
        # Dibujar power-ups
        self.gestor_power_ups.dibujar(screen, self.camara.x, self.camara.y)
        
        # Dibujar el personaje usando la cámara
        self.camara.dibujar_sprite(
            screen,
            self.donlucho.actor,
            voltear=not self.donlucho.mirando_derecha
        )
        
        # Dibujar enemigos usando la cámara
        for enemigo in self.gestor_enemigos.obtener_enemigos():
            if enemigo.esta_vivo:
                self.camara.dibujar_sprite(
                    screen,
                    enemigo.actor,
                    voltear=not enemigo.mirando_derecha
                )
                
                # Dibujar proyectiles de engrapadoras y enemigos a distancia
                if hasattr(enemigo, 'proyectiles') and len(enemigo.proyectiles) > 0:
                    for proyectil in enemigo.proyectiles:
                        if proyectil['activo']:
                            # Crear actor temporal para el proyectil
                            from pgzero.actor import Actor
                            proyectil_actor = Actor(enemigo.imagen_proyectil, 
                                                   pos=(proyectil['x'], proyectil['y']))
                            self.camara.dibujar_sprite(screen, proyectil_actor)
        
        # Dibujar jefe y sus proyectiles si existe
        if self.gestor_enemigos.jefe and self.gestor_enemigos.jefe.esta_vivo:
            self.camara.dibujar_sprite(
                screen,
                self.gestor_enemigos.jefe.actor,
                voltear=not self.gestor_enemigos.jefe.mirando_derecha
            )
            # Dibujar proyectiles del jefe
            self.gestor_enemigos.jefe.dibujar_proyectiles(screen, self.camara.x, self.camara.y)
        
        # Dibujar jefe del nivel 3 si existe CON EFECTOS ÉPICOS
        if isinstance(self.nivel_actual, Nivel3) and self.nivel_actual.jefe and self.nivel_actual.jefe.esta_vivo:
            tiempo = pygame.time.get_ticks() / 1000.0
            
            # Posición del jefe en pantalla
            jefe_x = self.nivel_actual.jefe.actor.x - self.camara.x
            jefe_y = self.nivel_actual.jefe.actor.y - self.camara.y
            
            # EFECTO 1: Aura roja pulsante alrededor del jefe
            radio_aura = 150 + int(30 * abs(math.sin(tiempo * 3)))
            for i in range(3):
                alpha_aura = int(50 - i * 15)
                color_aura = (255, 0, 0, alpha_aura)
                
                # Crear superficie con transparencia
                aura_surface = pygame.Surface((radio_aura * 2, radio_aura * 2), pygame.SRCALPHA)
                pygame.draw.circle(aura_surface, color_aura, (radio_aura, radio_aura), radio_aura - i * 20, 5)
                screen.surface.blit(aura_surface, (int(jefe_x - radio_aura), int(jefe_y - radio_aura)))
            
            # EFECTO 2: Rayos de energía giratorios
            for i in range(8):
                angulo = (tiempo * 2 + i * 45) % 360
                rad = math.radians(angulo)
                longitud = 100
                
                end_x = jefe_x + math.cos(rad) * longitud
                end_y = jefe_y + math.sin(rad) * longitud
                
                # Rayo con brillo
                pygame.draw.line(screen.surface, (255, 100, 100), 
                               (int(jefe_x), int(jefe_y)), 
                               (int(end_x), int(end_y)), 3)
            
            # EFECTO 3: Partículas flotantes rojas
            for i in range(15):
                particula_angulo = (tiempo * 50 + i * 24) % 360
                particula_rad = math.radians(particula_angulo)
                particula_dist = 80 + 30 * math.sin(tiempo * 2 + i)
                
                px = jefe_x + math.cos(particula_rad) * particula_dist
                py = jefe_y + math.sin(particula_rad) * particula_dist
                
                pygame.draw.circle(screen.surface, (255, 50, 50), (int(px), int(py)), 5)
            
            # Dibujar el jefe encima de los efectos
            self.camara.dibujar_sprite(
                screen,
                self.nivel_actual.jefe.actor,
                voltear=not self.nivel_actual.jefe.mirando_derecha
            )
            
            # EFECTO 4: Flash rojo en los bordes de la pantalla
            flash_intensity = int(30 * abs(math.sin(tiempo * 5)))
            border_surface = pygame.Surface((screen.width, screen.height), pygame.SRCALPHA)
            
            # Bordes rojos
            pygame.draw.rect(border_surface, (255, 0, 0, flash_intensity), 
                           (0, 0, screen.width, 20))  # Top
            pygame.draw.rect(border_surface, (255, 0, 0, flash_intensity), 
                           (0, screen.height - 20, screen.width, 20))  # Bottom
            pygame.draw.rect(border_surface, (255, 0, 0, flash_intensity), 
                           (0, 0, 20, screen.height))  # Left
            pygame.draw.rect(border_surface, (255, 0, 0, flash_intensity), 
                           (screen.width - 20, 0, 20, screen.height))  # Right
            
            screen.surface.blit(border_surface, (0, 0))
            
            # Dibujar sellos y fantasmas
            self.nivel_actual.jefe.dibujar_extras(screen, self.camara.x, self.camara.y)
        
        # Dibujar UI de oleadas (solo Nivel 1)
        if self.gestor_oleadas:
            self.gestor_oleadas.dibujar_ui(screen)
        
        # Dibujar HUD
        self.hud.dibujar(
            screen,
            self.donlucho,
            self.gestor_enemigos.contar_enemigos_vivos()
        )
        
        # Dibujar indicador de sala del jefe (solo nivel 3)
        if isinstance(self.nivel_actual, Nivel3) and not self.nivel_actual.jefe_spawneado:
            self._dibujar_indicador_jefe(screen)
        
        # Si estamos en Nivel 1 y cerca del final, mostrar mensaje
        if isinstance(self.nivel_actual, Nivel1):
            if self.donlucho.actor.x >= self.nivel_actual.nivel_ancho - 500:
                # Mensaje parpadeante
                tiempo = pygame.time.get_ticks() / 500.0
                if int(tiempo) % 2 == 0:
                    font = pygame.font.Font(None, 48)
                    texto = font.render("¡Presiona ESPACIO para ir al Nivel 2!", True, (255, 255, 0))
                    texto_x = (screen.width - texto.get_width()) // 2
                    texto_y = 100
                    # Sombra
                    texto_sombra = font.render("¡Presiona ESPACIO para ir al Nivel 2!", True, (0, 0, 0))
                    screen.surface.blit(texto_sombra, (texto_x + 3, texto_y + 3))
                    screen.surface.blit(texto, (texto_x, texto_y))
        
        # Si estamos en Nivel 2 en la azotea y hay puerta, mostrar mensaje
        if isinstance(self.nivel_actual, Nivel2) and self.nivel_actual.puerta_nivel_3:
            if self.donlucho.actor.y <= 3500:  # En la azotea
                # Mensaje parpadeante
                tiempo = pygame.time.get_ticks() / 500.0
                if int(tiempo) % 2 == 0:
                    font = pygame.font.Font(None, 48)
                    texto = font.render("🚪 ¡Presiona F para entrar al Nivel 3!", True, (100, 200, 255))
                    texto_x = (screen.width - texto.get_width()) // 2
                    texto_y = 100
                    # Sombra
                    texto_sombra = font.render("🚪 ¡Presiona F para entrar al Nivel 3!", True, (0, 0, 0))
                    screen.surface.blit(texto_sombra, (texto_x + 3, texto_y + 3))
                    screen.surface.blit(texto, (texto_x, texto_y))
        
        # Dibujar efectos activos del jugador
        self._dibujar_efectos_activos(screen)
        
        # Dibujar pantalla de victoria si el juego fue ganado
        if self.juego_ganado:
            self._dibujar_pantalla_victoria(screen)
    
    def _dibujar_indicador_jefe(self, screen):
        """
        Dibuja un indicador visual apuntando hacia la sala del jefe.
        
        Args:
            screen: Superficie de Pygame Zero
        """
        import pygame
        import math
        
        # Posición del centro de la sala del jefe
        jefe_x = self.nivel_actual.sala_jefe['x'] + self.nivel_actual.sala_jefe['ancho'] // 2
        jefe_y = self.nivel_actual.sala_jefe['y'] + self.nivel_actual.sala_jefe['alto'] // 2
        
        # Calcular dirección hacia el jefe
        dx = jefe_x - self.donlucho.actor.x
        dy = jefe_y - self.donlucho.actor.y
        distancia = math.sqrt(dx**2 + dy**2)
        
        # Dibujar información en la esquina superior derecha
        font = pygame.font.Font(None, 28)
        texto_distancia = font.render(f"👹 Jefe: {int(distancia)}m", True, (255, 100, 100))
        screen.surface.blit(texto_distancia, (screen.width - 200, 50))
        
        # Dibujar flecha apuntando al jefe
        if distancia > 100:  # Solo si está lejos
            angulo = math.atan2(dy, dx)
            
            # Dibujar flecha en el borde de la pantalla
            centro_x = screen.width // 2
            centro_y = screen.height // 2
            longitud_flecha = 80
            
            flecha_x = centro_x + math.cos(angulo) * longitud_flecha
            flecha_y = centro_y + math.sin(angulo) * longitud_flecha
            
            # Dibujar la flecha
            pygame.draw.circle(screen.surface, (255, 100, 100), (int(centro_x), int(centro_y)), 5)
            pygame.draw.line(screen.surface, (255, 100, 100), 
                           (centro_x, centro_y), (int(flecha_x), int(flecha_y)), 3)
            
            # Punta de la flecha
            punta_size = 10
            angulo_punta1 = angulo + 2.8
            angulo_punta2 = angulo - 2.8
            punta1_x = flecha_x + math.cos(angulo_punta1) * punta_size
            punta1_y = flecha_y + math.sin(angulo_punta1) * punta_size
            punta2_x = flecha_x + math.cos(angulo_punta2) * punta_size
            punta2_y = flecha_y + math.sin(angulo_punta2) * punta_size
            
            pygame.draw.polygon(screen.surface, (255, 100, 100), [
                (int(flecha_x), int(flecha_y)),
                (int(punta1_x), int(punta1_y)),
                (int(punta2_x), int(punta2_y))
            ])
    
    def _dibujar_pantalla_victoria(self, screen):
        """
        Dibuja la pantalla de victoria ÉPICA.
        
        Args:
            screen: Superficie de Pygame Zero
        """
        import pygame
        import random
        import math
        
        # Actualizar tiempo de victoria
        self.tiempo_victoria += 0.016  # Aproximadamente 60 FPS
        
        # Fondo con degradado dorado pulsante
        overlay = pygame.Surface((screen.width, screen.height))
        pulsacion = abs(math.sin(self.tiempo_victoria * 2)) * 50
        overlay.set_alpha(int(200 + pulsacion))
        overlay.fill((20, 10, 0))  # Dorado oscuro
        screen.surface.blit(overlay, (0, 0))
        
        # Texto principal "¡GANASTE!" con efecto de escala pulsante
        escala_pulso = 1.0 + math.sin(self.tiempo_victoria * 3) * 0.1
        tamaño_texto = int(120 * escala_pulso)
        font_grande = pygame.font.Font(None, tamaño_texto)
        
        # Colores arcoíris para el texto
        hue = (self.tiempo_victoria * 100) % 360
        r = int(128 + 127 * math.sin(math.radians(hue)))
        g = int(128 + 127 * math.sin(math.radians(hue + 120)))
        b = int(128 + 127 * math.sin(math.radians(hue + 240)))
        
        texto_ganaste = font_grande.render("¡GANASTE!", True, (r, g, b))
        rect_ganaste = texto_ganaste.get_rect(center=(screen.width // 2, screen.height // 2 - 100))
        
        # Sombra del texto
        texto_sombra = font_grande.render("¡GANASTE!", True, (0, 0, 0))
        rect_sombra = texto_sombra.get_rect(center=(screen.width // 2 + 5, screen.height // 2 - 95))
        screen.surface.blit(texto_sombra, rect_sombra)
        screen.surface.blit(texto_ganaste, rect_ganaste)
        
        # Subtexto
        font_mediano = pygame.font.Font(None, 48)
        texto_victoria = font_mediano.render("¡Has derrotado al Burócrata Supremo!", True, (255, 215, 0))
        rect_victoria = texto_victoria.get_rect(center=(screen.width // 2, screen.height // 2))
        screen.surface.blit(texto_victoria, rect_victoria)
        
        # Estadísticas con brillo
        font_pequeño = pygame.font.Font(None, 40)
        kills_text = f"🏆 Enemigos derrotados: {self.donlucho.enemigos_derrotados}"
        texto_kills = font_pequeño.render(kills_text, True, (255, 255, 100))
        rect_kills = texto_kills.get_rect(center=(screen.width // 2, screen.height // 2 + 80))
        screen.surface.blit(texto_kills, rect_kills)
        
        # Mensaje de cierre épico
        font_tiny = pygame.font.Font(None, 32)
        texto_gracias = font_tiny.render("¡ERES UN HÉROE! ¡Gracias por jugar!", True, (255, 200, 100))
        rect_gracias = texto_gracias.get_rect(center=(screen.width // 2, screen.height // 2 + 150))
        screen.surface.blit(texto_gracias, rect_gracias)
        
        # FUEGOS ARTIFICIALES - Partículas doradas cayendo
        for _ in range(50):
            x = random.randint(0, screen.width)
            y = int((random.random() * screen.height + self.tiempo_victoria * 100) % screen.height)
            size = random.randint(3, 8)
            brillo = random.randint(200, 255)
            color = (brillo, int(brillo * 0.8), random.randint(50, 150))
            pygame.draw.circle(screen.surface, color, (x, y), size)
        
        # Estrellas brillantes aleatorias
        for _ in range(30):
            x = random.randint(0, screen.width)
            y = random.randint(0, screen.height)
            if random.random() > 0.7:  # Parpadeo
                size = random.randint(2, 6)
                pygame.draw.circle(screen.surface, (255, 255, 255), (x, y), size)
    
    def _dibujar_efectos_activos(self, screen):
        """
        Dibuja los iconos de efectos activos del jugador.
        
        Args:
            screen: Superficie de Pygame Zero
        """
        # Deshabilitado - No mostrar efectos en pantalla para no entorpecer gameplay
        pass
