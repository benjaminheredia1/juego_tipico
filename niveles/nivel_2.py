"""
Nivel 2 del juego.
Nivel más vertical con plataformas y mecánicas únicas.
"""

from pgzero.builtins import Actor
import random


class Nivel2:
    """
    Clase que maneja el segundo nivel del juego.
    Nivel más vertical con plataformas y nuevos desafíos.
    """
    
    def __init__(self):
        """Inicializa el nivel 2."""
        self.nombre = "Nivel 2 - La Torre"
        self.completado = False
        
        # Inicialización tardía del fondo
        self.fondo = None
        self.fondo_inicializado = False
        
        # Sistema de cámara
        self.camera_x = 0
        self.camera_y = 0
        
        # Dimensiones del nivel (más alto que ancho - torre vertical)
        self.nivel_ancho = 30000   # Menos ancho que nivel 1
        self.nivel_alto = 20700    # Torre vertical con margen extra para la cámara
        
        # Factor de escala - más pequeño para que se vea mejor
        self.escala = 0.5
        
        # Sistema de biomas verticales (pisos de la torre)
        # Ahora usa el background específico del Nivel 2 - ajustado más arriba
        self.pisos = [
            {'nombre': 'sotano', 'y_inicio': 17000, 'y_fin': 20700, 'imagen': 'niveles/nivel_2/nicel_2_01'},
            {'nombre': 'planta_baja', 'y_inicio': 13500, 'y_fin': 17000, 'imagen': 'niveles/nivel_2/nicel_2_01'},
            {'nombre': 'piso_1', 'y_inicio': 10000, 'y_fin': 13500, 'imagen': 'niveles/nivel_2/nicel_2_01'},
            {'nombre': 'piso_2', 'y_inicio': 6500, 'y_fin': 10000, 'imagen': 'niveles/nivel_2/nicel_2_01'},
            {'nombre': 'piso_3', 'y_inicio': 3000, 'y_fin': 6500, 'imagen': 'niveles/nivel_2/nicel_2_01'},
            {'nombre': 'azotea', 'y_inicio': 0, 'y_fin': 3000, 'imagen': 'niveles/nivel_2/nicel_2_01'}
        ]
        self.piso_actual = None
        self.fondos_cargados = {}
        
        # Plataformas del nivel
        self.plataformas = []
        self._crear_plataformas()
        
        # Trampas y hazards
        self.trampas = []
        self._crear_trampas()
        
        # Checkpoints (para respawn) - distribuidos mejor
        self.checkpoints = [
            {'y': 19500, 'activado': False},
            {'y': 16500, 'activado': False},
            {'y': 13000, 'activado': False},
            {'y': 9500, 'activado': False},
            {'y': 6000, 'activado': False},
            {'y': 2500, 'activado': False}
        ]
        self.ultimo_checkpoint = 19500  # Spawn inicial
        
        # Escaleras para bajar entre pisos
        self.escaleras = []
        self._crear_escaleras()
        
        # Puerta negra al nivel 3 (aparecerá después de derrotar al jefe)
        self.puerta_nivel_3 = None
        # No crear la puerta automáticamente, se creará al derrotar al jefe
        
        # Objetivos
        self.objetivo = "Escala la torre y derrota al jefe en la azotea"
        self.enemigos_derrotados = 0
        self.enemigos_totales = 0
    
    def _crear_escaleras(self):
        """Crea las escaleras entre pisos."""
        # Definir las posiciones de cada piso y sus escaleras
        # Cada escalera está en un piso y lleva al piso de abajo
        pisos = [
            {'nombre': 'Sótano', 'y_piso': 20200, 'y_destino': 17400},
            {'nombre': 'Planta Baja', 'y_piso': 17400, 'y_destino': 13900},
            {'nombre': 'Piso 1', 'y_piso': 13900, 'y_destino': 10400},
            {'nombre': 'Piso 2', 'y_piso': 10400, 'y_destino': 6900},
            {'nombre': 'Piso 3', 'y_piso': 6900, 'y_destino': 3400},
        ]
        
        # Crear una escalera en cada piso
        for i, piso in enumerate(pisos):
            x_escalera = self.nivel_ancho // 2
            
            escalera = {
                'x': x_escalera - 200,
                'y': piso['y_piso'],  
                'ancho': 100,
                'alto': 400,  
                'color': (101, 67, 33),
                'piso_destino': i + 1,
                'y_destino': piso['y_destino']
            }
            self.escaleras.append(escalera)
            print(f"🪜 {piso['nombre']}: Escalera en Y={escalera['y']}-{escalera['y'] + escalera['alto']}, lleva a Y={escalera['y_destino']}")
    
    def _crear_puerta_nivel_3(self):
        """Crea una puerta negra aleatoria que lleva al nivel 3."""
        # Posibles ubicaciones de la puerta (Y de cada piso)
        pisos_disponibles = [
            {'nombre': 'Sótano', 'y': 20200},
            {'nombre': 'Planta Baja', 'y': 17400},
            {'nombre': 'Piso 1', 'y': 13900},
            {'nombre': 'Piso 2', 'y': 10400},
            {'nombre': 'Piso 3', 'y': 6900},
            {'nombre': 'Azotea', 'y': 3400}
        ]
        
        # Elegir un piso aleatorio
        piso_elegido = random.choice(pisos_disponibles)
        
        # Crear la puerta en una posición X aleatoria de ese piso
        x_puerta = random.randint(5000, self.nivel_ancho - 5000)
        
        self.puerta_nivel_3 = {
            'x': x_puerta,
            'y': piso_elegido['y'],
            'ancho': 150,
            'alto': 300,
            'color': (10, 10, 10),  # Negro
            'brillo': (50, 50, 50),  # Gris oscuro para el brillo
            'piso': piso_elegido['nombre']
        }
        
        print(f"🚪 Puerta al Nivel 3 creada en {piso_elegido['nombre']} (X={x_puerta}, Y={piso_elegido['y']})")
        
    def _crear_plataformas(self):
        """Crea las plataformas del nivel."""
        for y in range(19500, 500, -1000):  # Cada 1000px hacia arriba
            cantidad_plataformas = random.randint(3, 6)
            for i in range(cantidad_plataformas):
                x = random.randint(2000, self.nivel_ancho - 2000)
                ancho = random.randint(400, 800)
                alto = 40
                
                plataforma = {
                    'x': x,
                    'y': y,
                    'ancho': ancho,
                    'alto': alto,
                    'tipo': 'normal',
                    'color': (139, 69, 19)  # Marrón
                }
                self.plataformas.append(plataforma)
        
        # Plataformas móviles (cada 2000px)
        for y in range(18500, 2500, -2000):
            x_inicio = random.randint(3000, 10000)
            plataforma_movil = {
                'x': x_inicio,
                'y': y,
                'ancho': 600,
                'alto': 40,
                'tipo': 'movil',
                'velocidad': 2.0,
                'direccion': 1,
                'x_min': x_inicio - 1000,
                'x_max': x_inicio + 1000,
                'color': (50, 150, 50)  # Verde
            }
            self.plataformas.append(plataforma_movil)
    
    def _crear_trampas(self):
        """Crea las trampas del nivel."""
        # Pinchos cada cierta altura - ajustado al nuevo tamaño
        for y in range(19000, 1000, -1500):
            for x in range(5000, self.nivel_ancho - 5000, 1500):
                if random.random() < 0.3:  # 30% de probabilidad
                    trampa = {
                        'x': x,
                        'y': y + 100,  # Sobre el suelo
                        'ancho': 100,
                        'alto': 50,
                        'tipo': 'pinchos',
                        'dano': 20,
                        'activa': True,
                        'color': (200, 50, 50)  # Rojo
                    }
                    self.trampas.append(trampa)
        
        # Sierras giratorias - ajustado al nuevo tamaño
        for y in range(17500, 2500, -2500):
            for i in range(2):
                x = random.randint(5000, self.nivel_ancho - 5000)
                sierra = {
                    'x': x,
                    'y': y - 1000,
                    'radio': 80,
                    'tipo': 'sierra',
                    'dano': 30,
                    'rotacion': 0,
                    'velocidad_rotacion': 5,
                    'color': (150, 150, 150)  # Gris
                }
                self.trampas.append(sierra)
    
    def _inicializar_fondo(self):
        """Inicializa el fondo del nivel."""
        if not self.fondo_inicializado:
            import pygame
            
            # Cargar todos los pisos
            for piso in self.pisos:
                try:
                    actor = Actor(piso['imagen'])
                    ancho_escalado = int(actor.width * self.escala )
                    alto_escalado = int(actor.height * self.escala + 200)
                    actor._surf = pygame.transform.smoothscale(actor._surf, (ancho_escalado, alto_escalado))
                    
                    # No aplicar overlay - usar el fondo tal cual lo diseñaste
                    
                    actor._update_pos()
                    self.fondos_cargados[piso['nombre']] = actor
                except Exception as e:
                    print(f"⚠️ No se pudo cargar piso {piso['nombre']}: {e}")
            
            if self.fondos_cargados:
                primer_piso = list(self.fondos_cargados.values())[0]
                self.tile_ancho = primer_piso.width
                self.tile_alto = primer_piso.height
            else:
                # Si no se cargó ningún fondo, usar valores por defecto
                print("⚠️ ERROR: No se pudo cargar ningún fondo para Nivel 2")
                self.tile_ancho = 1920
                self.tile_alto = 1080
            
            self.fondo_inicializado = True
    
    def _obtener_piso_actual(self, camera_y):
        """
        Determina qué piso mostrar según la posición de la cámara.
        
        Args:
            camera_y (float): Posición Y de la cámara
            
        Returns:
            Actor: Fondo del piso actual
        """
        for piso in self.pisos:
            if piso['y_inicio'] <= camera_y <= piso['y_fin']:
                if piso['nombre'] != self.piso_actual:
                    self.piso_actual = piso['nombre']
                    print(f"🏢 Piso: {piso['nombre'].upper().replace('_', ' ')}")
                return self.fondos_cargados.get(piso['nombre'])
        
        return list(self.fondos_cargados.values())[0] if self.fondos_cargados else None
    
    def actualizar_camara(self, personaje_x, personaje_y, pantalla_ancho, pantalla_alto):
        """
        Actualiza la posición de la cámara para seguir al personaje.
        
        Args:
            personaje_x (float): Posición X del personaje
            personaje_y (float): Posición Y del personaje
            pantalla_ancho (int): Ancho de la ventana
            pantalla_alto (int): Alto de la ventana
        """
        # Centrar la cámara en el personaje
        self.camera_x = personaje_x - pantalla_ancho // 2
        self.camera_y = personaje_y - pantalla_alto // 2
        
        # Limitar la cámara a los bordes del nivel
        self.camera_x = max(0, min(self.camera_x, self.nivel_ancho - pantalla_ancho))
        self.camera_y = max(0, min(self.camera_y, self.nivel_alto - pantalla_alto))
    
    def actualizar(self, dt):
        """
        Actualiza la lógica del nivel.
        
        Args:
            dt (float): Delta time
        """
        # Actualizar plataformas móviles
        for plataforma in self.plataformas:
            if plataforma['tipo'] == 'movil':
                plataforma['x'] += plataforma['velocidad'] * plataforma['direccion']
                
                # Cambiar dirección en los límites
                if plataforma['x'] <= plataforma['x_min']:
                    plataforma['direccion'] = 1
                elif plataforma['x'] >= plataforma['x_max']:
                    plataforma['direccion'] = -1
        
        # Actualizar sierras giratorias
        for trampa in self.trampas:
            if trampa['tipo'] == 'sierra':
                trampa['rotacion'] += trampa['velocidad_rotacion']
                if trampa['rotacion'] >= 360:
                    trampa['rotacion'] -= 360
        
        # Verificar si el nivel está completado
        if self.enemigos_totales > 0 and self.enemigos_derrotados >= self.enemigos_totales:
            self.completado = True
    
    def verificar_colision_plataforma(self, personaje):
        """
        Verifica si el personaje está sobre una plataforma.
        
        Args:
            personaje: Personaje del jugador
            
        Returns:
            dict or None: Plataforma si hay colisión, None si no
        """
        for plataforma in self.plataformas:
            # Verificar colisión desde arriba
            if (plataforma['x'] <= personaje.actor.x <= plataforma['x'] + plataforma['ancho'] and
                plataforma['y'] - 20 <= personaje.actor.y <= plataforma['y'] + plataforma['alto']):
                return plataforma
        return None
    
    def verificar_colision_trampa(self, personaje):
        """
        Verifica si el personaje toca una trampa.
        
        Args:
            personaje: Personaje del jugador
            
        Returns:
            int: Daño de la trampa, 0 si no hay colisión
        """
        for trampa in self.trampas:
            if not trampa.get('activa', True):
                continue
            
            if trampa['tipo'] == 'pinchos':
                if (trampa['x'] <= personaje.actor.x <= trampa['x'] + trampa['ancho'] and
                    trampa['y'] <= personaje.actor.y <= trampa['y'] + trampa['alto']):
                    return trampa['dano']
            
            elif trampa['tipo'] == 'sierra':
                distancia = ((personaje.actor.x - trampa['x']) ** 2 + 
                           (personaje.actor.y - trampa['y']) ** 2) ** 0.5
                if distancia < trampa['radio'] + 30:
                    return trampa['dano']
        
        return 0
    
    def verificar_escalera(self, personaje):
        """
        Verifica si el personaje está sobre una escalera.
        
        Args:
            personaje: Personaje del jugador
            
        Returns:
            dict or None: Escalera si está sobre ella, None si no
        """
        for i, escalera in enumerate(self.escaleras):
            if (escalera['x'] <= personaje.actor.x <= escalera['x'] + escalera['ancho'] and
                escalera['y'] <= personaje.actor.y <= escalera['y'] + escalera['alto']):
                print(f"✅ Jugador EN escalera {i}: X={personaje.actor.x}, Y={personaje.actor.y}")
                return escalera
        return None
    
    def verificar_puerta_nivel_3(self, personaje):
        """
        Verifica si el personaje está sobre la puerta al nivel 3.
        
        Args:
            personaje: Personaje del jugador
            
        Returns:
            bool: True si está sobre la puerta
        """
        if self.puerta_nivel_3 is None:
            return False
            
        puerta = self.puerta_nivel_3
        if (puerta['x'] <= personaje.actor.x <= puerta['x'] + puerta['ancho'] and
            puerta['y'] - puerta['alto'] <= personaje.actor.y <= puerta['y']):
            print(f"🚪 Jugador en puerta al Nivel 3!")
            return True
        return False
    
    def verificar_checkpoint(self, personaje_y):
        """
        Verifica si el jugador alcanzó un checkpoint.
        
        Args:
            personaje_y (float): Posición Y del personaje
            
        Returns:
            bool: True si se activó un nuevo checkpoint
        """
        for checkpoint in self.checkpoints:
            if not checkpoint['activado'] and abs(personaje_y - checkpoint['y']) < 500:
                checkpoint['activado'] = True
                self.ultimo_checkpoint = checkpoint['y']
                print(f"✅ CHECKPOINT! (Y: {checkpoint['y']})")
                return True
        return False
    
    def dibujar(self, screen, camera_x=0, camera_y=0):
        """
        Dibuja el nivel en la pantalla.
        
        Args:
            screen: Superficie de Pygame Zero
            camera_x (float): Desplazamiento horizontal de la cámara
            camera_y (float): Desplazamiento vertical de la cámara
        """
        import pygame
        
        # Inicializar el fondo si es necesario
        self._inicializar_fondo()
        
        # Obtener el piso actual
        fondo_actual = self._obtener_piso_actual(camera_y)
        
        # Dibujar el fondo repetido
        if fondo_actual:
            fondo_surface = fondo_actual._surf
            
            inicio_x = int(camera_x // self.tile_ancho) * self.tile_ancho
            inicio_y = int(camera_y // self.tile_alto) * self.tile_alto
            
            y = inicio_y
            while y < camera_y + screen.height + self.tile_alto:
                x = inicio_x
                while x < camera_x + screen.width + self.tile_ancho:
                    pantalla_x = x - camera_x
                    pantalla_y = y - camera_y
                    screen.blit(fondo_surface, (pantalla_x, pantalla_y))
                    x += self.tile_ancho
                y += self.tile_alto
        
        # Dibujar plataformas
        for plataforma in self.plataformas:
            pos_x = plataforma['x'] - camera_x
            pos_y = plataforma['y'] - camera_y
            
            # Solo dibujar si está en pantalla
            if -100 < pos_x < screen.width + 100 and -100 < pos_y < screen.height + 100:
                pygame.draw.rect(screen.surface, plataforma['color'],
                               (pos_x, pos_y, plataforma['ancho'], plataforma['alto']))
                
                # Borde más oscuro
                pygame.draw.rect(screen.surface, (100, 50, 0),
                               (pos_x, pos_y, plataforma['ancho'], plataforma['alto']), 3)
        
        # Dibujar trampas
        for trampa in self.trampas:
            if not trampa.get('activa', True):
                continue
            
            if trampa['tipo'] == 'pinchos':
                pos_x = trampa['x'] - camera_x
                pos_y = trampa['y'] - camera_y
                
                if -100 < pos_x < screen.width + 100 and -100 < pos_y < screen.height + 100:
                    # Dibujar triángulos para pinchos
                    for i in range(0, trampa['ancho'], 30):
                        points = [
                            (pos_x + i, pos_y + trampa['alto']),
                            (pos_x + i + 15, pos_y),
                            (pos_x + i + 30, pos_y + trampa['alto'])
                        ]
                        pygame.draw.polygon(screen.surface, trampa['color'], points)
            
            elif trampa['tipo'] == 'sierra':
                pos_x = trampa['x'] - camera_x
                pos_y = trampa['y'] - camera_y
                
                if -100 < pos_x < screen.width + 100 and -100 < pos_y < screen.height + 100:
                    # Dibujar sierra circular
                    pygame.draw.circle(screen.surface, trampa['color'],
                                     (int(pos_x), int(pos_y)), trampa['radio'])
                    
                    # Dibujar "dientes" de sierra
                    import math
                    for angle in range(0, 360, 30):
                        rad = math.radians(angle + trampa['rotacion'])
                        end_x = int(pos_x + math.cos(rad) * trampa['radio'])
                        end_y = int(pos_y + math.sin(rad) * trampa['radio'])
                        pygame.draw.line(screen.surface, (50, 50, 50),
                                       (int(pos_x), int(pos_y)), (end_x, end_y), 5)
        
        # Dibujar escaleras
        for escalera in self.escaleras:
            pos_x = escalera['x'] - camera_x
            pos_y = escalera['y'] - camera_y
            
            # Solo dibujar si está en pantalla
            if -100 < pos_x < screen.width + 100 and -100 < pos_y < screen.height + 100:
                # Fondo de la escalera
                pygame.draw.rect(screen.surface, escalera['color'],
                               (pos_x, pos_y, escalera['ancho'], escalera['alto']))
                
                # Dibujar peldaños
                num_peldanos = 8
                alto_peldano = escalera['alto'] // num_peldanos
                for i in range(num_peldanos):
                    y_peldano = pos_y + (i * alto_peldano)
                    # Línea más clara para el peldaño
                    pygame.draw.line(screen.surface, (160, 120, 80),
                                   (pos_x, int(y_peldano)), 
                                   (pos_x + escalera['ancho'], int(y_peldano)), 4)
                
                # Borde de la escalera
                pygame.draw.rect(screen.surface, (80, 50, 20),
                               (pos_x, pos_y, escalera['ancho'], escalera['alto']), 3)
                
                # Texto indicador "BAJAR (S)"
                import pygame.font
                font = pygame.font.Font(None, 24)
        
        # Dibujar puerta al nivel 3
        if self.puerta_nivel_3:
            puerta = self.puerta_nivel_3
            pos_x = puerta['x'] - camera_x
            pos_y = puerta['y'] - camera_y
            
            # Solo dibujar si está en pantalla
            if -200 < pos_x < screen.width + 200 and -400 < pos_y < screen.height + 400:
                # Puerta negra principal
                pygame.draw.rect(screen.surface, puerta['color'],
                               (pos_x, pos_y - puerta['alto'], puerta['ancho'], puerta['alto']))
                
                # Efecto de brillo/aura alrededor
                for offset in range(3):
                    pygame.draw.rect(screen.surface, puerta['brillo'],
                                   (pos_x - offset * 2, pos_y - puerta['alto'] - offset * 2, 
                                    puerta['ancho'] + offset * 4, puerta['alto'] + offset * 4), 2)
                
                # Marco dorado
                pygame.draw.rect(screen.surface, (212, 175, 55),
                               (pos_x - 5, pos_y - puerta['alto'] - 5, 
                                puerta['ancho'] + 10, puerta['alto'] + 10), 5)
                
                # Texto "NIVEL 3"
                import pygame.font
                font_grande = pygame.font.Font(None, 36)
                font_pequeño = pygame.font.Font(None, 24)
                
                texto_nivel = font_grande.render("NIVEL 3", True, (255, 215, 0))
                texto_entrar = font_pequeño.render("Presiona F", True, (200, 200, 200))
                
                texto_rect_nivel = texto_nivel.get_rect(center=(pos_x + puerta['ancho'] // 2, 
                                                                  pos_y - puerta['alto'] // 2 - 20))
                texto_rect_entrar = texto_entrar.get_rect(center=(pos_x + puerta['ancho'] // 2, 
                                                                    pos_y - puerta['alto'] // 2 + 20))
                
                screen.surface.blit(texto_nivel, texto_rect_nivel)
                screen.surface.blit(texto_entrar, texto_rect_entrar)
        
        # Dibujar separadores de pisos - LÍNEAS MARRONES NOTORIAS
        separadores_pisos = [
            20650,  # Fondo del sótano (suelo inferior)
            20310,  # Plataforma donde inicia Don Lucho
            17500,  # Separador sótano -> planta baja
            14000,  # Separador planta baja -> piso 1
            10500,  # Separador piso 1 -> piso 2
            7000,   # Separador piso 2 -> piso 3
            3500,   # Separador piso 3 -> azotea
            0       # Techo
        ]
        
        for y_piso in separadores_pisos:
            pos_y = y_piso - camera_y
            
            # Dibujar si está visible en pantalla
            if -30 < pos_y < screen.height + 30:
                # Línea principal MARRÓN GRUESA (suelo/piso)
                pygame.draw.line(screen.surface, (139, 69, 19),  # Marrón (SaddleBrown)
                               (0, int(pos_y)), (screen.width, int(pos_y)), 25)
                # Línea superior más clara (borde iluminado)
                pygame.draw.line(screen.surface, (205, 133, 63),  # Marrón claro (Peru)
                               (0, int(pos_y - 12)), (screen.width, int(pos_y - 12)), 5)
                # Línea inferior oscura (sombra)
                pygame.draw.line(screen.surface, (101, 67, 33),  # Marrón oscuro
                               (0, int(pos_y + 12)), (screen.width, int(pos_y + 12)), 5)
                # Línea central decorativa
                pygame.draw.line(screen.surface, (160, 82, 45),  # Sienna
                               (0, int(pos_y)), (screen.width, int(pos_y)), 3)
        
        # Dibujar checkpoints
        for checkpoint in self.checkpoints:
            pos_y = checkpoint['y'] - camera_y
            
            if 0 < pos_y < screen.height:
                color = (0, 255, 0) if checkpoint['activado'] else (100, 100, 100)
                # Línea horizontal indicando checkpoint
                pygame.draw.line(screen.surface, color,
                               (0, int(pos_y)), (screen.width, int(pos_y)), 3)
    
    def esta_completado(self):
        """
        Verifica si el nivel está completado.
        
        Returns:
            bool: True si el nivel está completado
        """
        return self.completado
    
    def reiniciar(self):
        """Reinicia el nivel a su estado inicial."""
        self.completado = False
        self.enemigos_derrotados = 0
        for checkpoint in self.checkpoints:
            checkpoint['activado'] = False
        self.ultimo_checkpoint = 38000
