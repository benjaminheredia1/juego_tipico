"""
Nivel 3 del juego - El Laberinto Oscuro.
Un nivel más complejo con pasillos, salas secretas y desafíos únicos.
"""

from pgzero.builtins import Actor
import random


class Nivel3:
    """
    Clase que maneja el tercer nivel del juego.
    Nivel tipo laberinto con múltiples salas y caminos.
    """
    
    def __init__(self):
        """Inicializa el nivel 3."""
        self.nombre = "Nivel 3 - El Laberinto Oscuro"
        self.completado = False
        
        # Inicialización tardía del fondo
        self.fondo = None
        self.fondo_inicializado = False
        
        # Sistema de cámara
        self.camera_x = 0
        self.camera_y = 0
        
        # Dimensiones del nivel (grandes para el laberinto completo)
        self.nivel_ancho = 20000  # Ancho del laberinto completo
        self.nivel_alto = 35000   # Alto del laberinto completo
        
        # Factor de escala (aumentado para fondo más grande)
        self.escala = 0.8  # Aumentado de 0.5 a 0.8
        
        # Posición de inicio - DEFINIR ANTES de crear salas especiales
        self.spawn_x = 1500   # En la primera columna de salas
        self.spawn_y = 1500   # En la primera fila de salas
        
        # Sistema de salas del laberinto
        self.salas = []
        self.pasillos = []
        self._crear_laberinto()

        # Las dimensiones ya están establecidas arriba (5000x3000)
        # No es necesario recalcularlas desde las salas
        
        # Paredes del laberinto (deshabilitadas para permitir movimiento libre)
        self.paredes = []
        # self._crear_paredes()  # Comentado para permitir movimiento libre
        
        # Puertas secretas
        self.puertas_secretas = []
        self._crear_puertas_secretas()
        
        # Salas especiales
        self.sala_tesoro = None
        self.sala_jefe = None
        self._crear_salas_especiales()
        
        # Trampas y hazards
        self.trampas = []
        self._crear_trampas()
        
        # Checkpoints
        self.checkpoints = []
        self._crear_checkpoints()
        self.ultimo_checkpoint = None
        
        # Iluminación (el nivel está oscuro)
        self.radio_vision = 800  # Radio de visión del jugador
        self.oscuridad = True
        
        # Llaves y puertas cerradas
        self.llaves_recolectadas = 0
        self.puertas_cerradas = []
        self._crear_puertas_cerradas()
        
        # Objetivos
        self.objetivo = "Encuentra la salida del laberinto y derrota al jefe final"
        self.enemigos_derrotados = 0
        self.enemigos_totales = 0
        
        # Jefe del nivel
        self.jefe = None
        self.jefe_spawneado = False
        
    def _crear_laberinto(self):
        """Crea la estructura del laberinto con salas y pasillos."""
        # Crear una cuadrícula de salas
        ancho_sala = 2000
        alto_sala = 1500
        margen = 500
        
        # Número de salas en el laberinto (8x6 = 48 salas)
        filas = 6
        columnas = 8
        
        for fila in range(filas):
            for col in range(columnas):
                x = col * (ancho_sala + margen) + 1000
                y = fila * (alto_sala + margen) + 20000
                
                sala = {
                    'x': x,
                    'y': y,
                    'ancho': ancho_sala,
                    'alto': alto_sala,
                    'fila': fila,
                    'columna': col,
                    'visitada': False,
                    'tiene_enemigos': random.random() > 0.3,  # 70% de salas con enemigos
                    'tiene_trampa': random.random() > 0.7,    # 30% con trampas
                    'color': (40, 40, 50)  # Color oscuro
                }
                self.salas.append(sala)
        
        # Crear pasillos entre salas adyacentes (algunos aleatorios para hacer el laberinto)
        for sala in self.salas:
            # Conectar con sala de la derecha (70% probabilidad)
            if sala['columna'] < columnas - 1 and random.random() > 0.3:
                pasillo = {
                    'x': sala['x'] + sala['ancho'],
                    'y': sala['y'] + sala['alto'] // 2 - 100,
                    'ancho': margen,
                    'alto': 200,
                    'horizontal': True
                }
                self.pasillos.append(pasillo)
            
            # Conectar con sala de abajo (70% probabilidad)
            if sala['fila'] < filas - 1 and random.random() > 0.3:
                pasillo = {
                    'x': sala['x'] + sala['ancho'] // 2 - 100,
                    'y': sala['y'] + sala['alto'],
                    'ancho': 200,
                    'alto': margen,
                    'horizontal': False
                }
                self.pasillos.append(pasillo)
        
        print(f"🏰 Laberinto creado: {len(self.salas)} salas, {len(self.pasillos)} pasillos")
    
    def _crear_paredes(self):
        """Crea las paredes del laberinto."""
        # Las paredes son los límites de cada sala
        for sala in self.salas:
            # Paredes de la sala (4 lados)
            paredes_sala = [
                # Pared superior
                {'x': sala['x'], 'y': sala['y'], 'ancho': sala['ancho'], 'alto': 20},
                # Pared inferior
                {'x': sala['x'], 'y': sala['y'] + sala['alto'], 'ancho': sala['ancho'], 'alto': 20},
                # Pared izquierda
                {'x': sala['x'], 'y': sala['y'], 'ancho': 20, 'alto': sala['alto']},
                # Pared derecha
                {'x': sala['x'] + sala['ancho'], 'y': sala['y'], 'ancho': 20, 'alto': sala['alto']}
            ]
            self.paredes.extend(paredes_sala)
    
    def _crear_puertas_secretas(self):
        """Crea puertas secretas en el laberinto."""
        # Agregar 5 puertas secretas aleatorias
        salas_con_puertas = random.sample(self.salas, 5)
        
        for sala in salas_con_puertas:
            puerta = {
                'x': sala['x'] + sala['ancho'] // 2 - 50,
                'y': sala['y'] + sala['alto'] // 2 - 75,
                'ancho': 100,
                'alto': 150,
                'descubierta': False,
                'color_oculta': (40, 40, 50),
                'color_visible': (139, 69, 19)
            }
            self.puertas_secretas.append(puerta)
    
    def _crear_salas_especiales(self):
        """Crea salas especiales: sala del tesoro y sala del jefe."""
        # Sala del tesoro (en una esquina)
        sala_tesoro_base = random.choice([s for s in self.salas if s['fila'] < 2])
        self.sala_tesoro = {
            'x': sala_tesoro_base['x'],
            'y': sala_tesoro_base['y'],
            'ancho': sala_tesoro_base['ancho'],
            'alto': sala_tesoro_base['alto'],
            'color': (50, 50, 20),  # Dorado oscuro
            'visitada': False
        }
        
        # Sala del jefe (JUSTO DONDE SPAWNEAS - para acceso inmediato)
        self.sala_jefe = {
            'x': self.spawn_x - 1000,  # Centrada en el spawn
            'y': self.spawn_y - 1000,  # Centrada en el spawn
            'ancho': 2000,
            'alto': 2000,
            'color': (60, 20, 20),  # Rojo oscuro
            'jefe_derrotado': False
        }
        
        print(f"💰 Sala del tesoro en (X={self.sala_tesoro['x']}, Y={self.sala_tesoro['y']})")
        print(f"👹 Sala del jefe en (X={self.sala_jefe['x']}, Y={self.sala_jefe['y']}) - ¡JUSTO EN TU POSICIÓN!")
    
    def _crear_trampas(self):
        """Crea trampas en el laberinto."""
        # Agregar trampas en salas marcadas
        for sala in self.salas:
            if sala['tiene_trampa']:
                num_trampas = random.randint(1, 3)
                for _ in range(num_trampas):
                    x = random.randint(sala['x'] + 200, sala['x'] + sala['ancho'] - 200)
                    y = random.randint(sala['y'] + 200, sala['y'] + sala['alto'] - 200)
                    
                    trampa = {
                        'x': x,
                        'y': y,
                        'radio': 80,
                        'activa': True,
                        'dano': 15,
                        'color': (200, 0, 0)
                    }
                    self.trampas.append(trampa)
        
        print(f"⚠️ {len(self.trampas)} trampas creadas")
    
    def _crear_checkpoints(self):
        """Crea checkpoints distribuidos en el laberinto."""
        # Checkpoints cada 2 filas de salas
        for fila in range(0, 6, 2):
            sala_checkpoint = random.choice([s for s in self.salas if s['fila'] == fila])
            checkpoint = {
                'x': sala_checkpoint['x'] + sala_checkpoint['ancho'] // 2,
                'y': sala_checkpoint['y'] + sala_checkpoint['alto'] // 2,
                'activado': False,
                'radio': 100
            }
            self.checkpoints.append(checkpoint)
        
        # Activar el primer checkpoint
        if self.checkpoints:
            self.checkpoints[0]['activado'] = True
            self.ultimo_checkpoint = (self.checkpoints[0]['x'], self.checkpoints[0]['y'])
    
    def _crear_puertas_cerradas(self):
        """Crea puertas que requieren llaves."""
        # 3 puertas cerradas que bloquean el avance
        salas_con_puertas = random.sample([s for s in self.salas if s['fila'] in [2, 3, 4]], 3)
        
        for sala in salas_con_puertas:
            puerta = {
                'x': sala['x'] + sala['ancho'] // 2 - 50,
                'y': sala['y'],
                'ancho': 100,
                'alto': 20,
                'abierta': False,
                'llave_requerida': 1
            }
            self.puertas_cerradas.append(puerta)
    
    def verificar_checkpoint(self, personaje_x, personaje_y):
        """
        Verifica si el jugador alcanzó un checkpoint.
        
        Args:
            personaje_x (float): Posición X del personaje
            personaje_y (float): Posición Y del personaje
            
        Returns:
            bool: True si se activó un nuevo checkpoint
        """
        for checkpoint in self.checkpoints:
            if not checkpoint['activado']:
                distancia_x = abs(personaje_x - checkpoint['x'])
                distancia_y = abs(personaje_y - checkpoint['y'])
                if distancia_x < checkpoint['radio'] and distancia_y < checkpoint['radio']:
                    checkpoint['activado'] = True
                    self.ultimo_checkpoint = (checkpoint['x'], checkpoint['y'])
                    print(f"✅ CHECKPOINT! (X: {checkpoint['x']}, Y: {checkpoint['y']})")
                    return True
        return False
    
    def verificar_sala_tesoro(self, personaje_x, personaje_y):
        """Verifica si el jugador entró a la sala del tesoro."""
        if self.sala_tesoro and not self.sala_tesoro['visitada']:
            if (self.sala_tesoro['x'] <= personaje_x <= self.sala_tesoro['x'] + self.sala_tesoro['ancho'] and
                self.sala_tesoro['y'] <= personaje_y <= self.sala_tesoro['y'] + self.sala_tesoro['alto']):
                self.sala_tesoro['visitada'] = True
                print("💰 ¡Encontraste la sala del tesoro!")
                return True
        return False
    
    def verificar_sala_jefe(self, personaje_x, personaje_y):
        """Verifica si el jugador entró a la sala del jefe."""
        if self.sala_jefe:
            if (self.sala_jefe['x'] <= personaje_x <= self.sala_jefe['x'] + self.sala_jefe['ancho'] and
                self.sala_jefe['y'] <= personaje_y <= self.sala_jefe['y'] + self.sala_jefe['alto']):
                # Spawnear jefe si no está spawneado
                if not self.jefe_spawneado:
                    self.spawn_jefe()
                return True
        return False
    
    def spawn_jefe(self):
        """Crea el jefe en la sala del jefe."""
        from personajes.jefe_nivel_3 import JefeNivel3
        
        # Posición del jefe en el centro de su sala
        jefe_x = self.sala_jefe['x'] + self.sala_jefe['ancho'] // 2
        jefe_y = self.sala_jefe['y'] + self.sala_jefe['alto'] // 2
        
        self.jefe = JefeNivel3(jefe_x, jefe_y)
        self.jefe_spawneado = True
        
        print(f"👹 ¡El Burócrata Supremo ha aparecido en ({jefe_x}, {jefe_y})!")
    
    def recolectar_llave(self):
        """Incrementa el contador de llaves."""
        self.llaves_recolectadas += 1
        print(f"🔑 Llave recolectada! Total: {self.llaves_recolectadas}")
        
        # Abrir puertas si hay suficientes llaves
        for puerta in self.puertas_cerradas:
            if not puerta['abierta'] and self.llaves_recolectadas >= puerta['llave_requerida']:
                puerta['abierta'] = True
                print("🚪 ¡Puerta desbloqueada!")
    
    def verificar_trampa(self, personaje_x, personaje_y):
        """
        Verifica si el personaje pisó una trampa.
        
        Args:
            personaje_x (float): Posición X del personaje
            personaje_y (float): Posición Y del personaje
            
        Returns:
            int: Daño de la trampa si la pisó, 0 si no
        """
        for trampa in self.trampas:
            if trampa['activa']:
                distancia_x = abs(personaje_x - trampa['x'])
                distancia_y = abs(personaje_y - trampa['y'])
                if distancia_x < trampa['radio'] and distancia_y < trampa['radio']:
                    trampa['activa'] = False  # Desactivar después de activarse
                    print(f"💥 ¡Trampa activada! Daño: {trampa['dano']}")
                    return trampa['dano']
        return 0
    
    def _inicializar_fondo(self):
        """Inicializa el fondo del nivel."""
        if not self.fondo_inicializado:
            import pygame
            try:
                # Intentar cargar directamente con pygame
                imagen_path = "/home/benjaminheredia/Documentos/Desarrollo de videojuegos/juego/images/niveles/nivel_3/nivel_3.png"
                superficie = pygame.image.load(imagen_path)
                
                # ESCALAR la imagen según self.escala (como en nivel 1)
                ancho_escalado = int(superficie.get_width() * self.escala)
                alto_escalado = int(superficie.get_height() * self.escala)
                superficie_escalada = pygame.transform.smoothscale(superficie, (ancho_escalado, alto_escalado))
                
                # Crear un Actor personalizado
                self.fondo = type('Fondo', (), {})()
                self.fondo._surf = superficie_escalada
                self.fondo.width = ancho_escalado
                self.fondo.height = alto_escalado
                
                self.fondo_inicializado = True
                print(f"✅ Fondo nivel 3 escalado ({self.escala}x): {self.fondo.width}x{self.fondo.height}")
            except Exception as e:
                print(f"❌ Error cargando fondo nivel 3: {e}")
                self.fondo = None
                self.fondo_inicializado = True
    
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
        
        # Dibujar el fondo repetido (tiling) como en el nivel 1
        if self.fondo and hasattr(self.fondo, '_surf'):
            fondo_surface = self.fondo._surf
            tile_ancho = self.fondo.width
            tile_alto = self.fondo.height
            
            # Calcular qué tiles son visibles en la pantalla actual
            inicio_x = int(camera_x // tile_ancho) * tile_ancho
            inicio_y = int(camera_y // tile_alto) * tile_alto
            
            # Offset para mover el fondo más abajo (ajustable)
            offset_y_fondo = 200  # Píxeles hacia abajo
            
            # Dibujar tiles suficientes para cubrir la pantalla
            y = inicio_y
            while y < camera_y + screen.height + tile_alto:
                x = inicio_x
                while x < camera_x + screen.width + tile_ancho:
                    # Calcular posición en pantalla con offset
                    pantalla_x = x - camera_x
                    pantalla_y = y - camera_y + offset_y_fondo
                    
                    # Dibujar el tile
                    screen.surface.blit(fondo_surface, (pantalla_x, pantalla_y))
                    
                    x += tile_ancho
                y += tile_alto
        else:
            # Si no hay fondo, llenar con color oscuro
            screen.surface.fill((15, 15, 25))
        
        # El fondo ya se dibujó arriba, no necesitamos baldosas adicionales
        
        # AHORA dibujar salas y pasillos ENCIMA de las baldosas
        # Primero dibujar pasillos (para que las salas queden encima)
        for pasillo in self.pasillos:
            pos_x = pasillo['x'] - camera_x
            pos_y = pasillo['y'] - camera_y
            
            if -200 < pos_x < screen.width + 200 and -200 < pos_y < screen.height + 200:
                # Borde del pasillo más sutil para no tapar el fondo
                pygame.draw.rect(screen.surface, (80, 80, 90),
                               (pos_x, pos_y, pasillo['ancho'], pasillo['alto']), 2)
        
        # Dibujar salas
        salas_dibujadas = 0
        for sala in self.salas:
            pos_x = sala['x'] - camera_x
            pos_y = sala['y'] - camera_y
            
            # Solo dibujar si está en pantalla
            if -sala['ancho'] < pos_x < screen.width + sala['ancho'] and -sala['alto'] < pos_y < screen.height + sala['alto']:
                salas_dibujadas += 1
                
                # Borde de la sala más sutil para no tapar el fondo
                pygame.draw.rect(screen.surface, (80, 80, 90),
                               (pos_x, pos_y, sala['ancho'], sala['alto']), 2)
                
                # Indicador si la sala tiene enemigos
                if sala['tiene_enemigos']:
                    pygame.draw.circle(screen.surface, (150, 50, 50),
                                     (int(pos_x + 30), int(pos_y + 30)), 8)
        
        # Dibujar sala del tesoro
        if self.sala_tesoro:
            pos_x = self.sala_tesoro['x'] - camera_x
            pos_y = self.sala_tesoro['y'] - camera_y
            
            if -1000 < pos_x < screen.width + 1000 and -1000 < pos_y < screen.height + 1000:
                pygame.draw.rect(screen.surface, self.sala_tesoro['color'],
                               (pos_x, pos_y, self.sala_tesoro['ancho'], self.sala_tesoro['alto']))
                pygame.draw.rect(screen.surface, (212, 175, 55),
                               (pos_x, pos_y, self.sala_tesoro['ancho'], self.sala_tesoro['alto']), 5)
                
                # Texto "TESORO"
                if not self.sala_tesoro['visitada']:
                    font = pygame.font.Font(None, 48)
                    texto = font.render("TESORO", True, (255, 215, 0))
                    texto_rect = texto.get_rect(center=(pos_x + self.sala_tesoro['ancho'] // 2, 
                                                         pos_y + self.sala_tesoro['alto'] // 2))
                    screen.surface.blit(texto, texto_rect)
        
        # Dibujar sala del jefe
        if self.sala_jefe:
            pos_x = self.sala_jefe['x'] - camera_x
            pos_y = self.sala_jefe['y'] - camera_y
            
            if -2000 < pos_x < screen.width + 2000 and -2000 < pos_y < screen.height + 2000:
                pygame.draw.rect(screen.surface, self.sala_jefe['color'],
                               (pos_x, pos_y, self.sala_jefe['ancho'], self.sala_jefe['alto']))
                pygame.draw.rect(screen.surface, (150, 0, 0),
                               (pos_x, pos_y, self.sala_jefe['ancho'], self.sala_jefe['alto']), 8)
                
                # Texto "JEFE"
                if not self.sala_jefe['jefe_derrotado']:
                    font = pygame.font.Font(None, 64)
                    texto = font.render("JEFE", True, (255, 0, 0))
                    texto_rect = texto.get_rect(center=(pos_x + self.sala_jefe['ancho'] // 2, 
                                                         pos_y + self.sala_jefe['alto'] // 2))
                    screen.surface.blit(texto, texto_rect)
        
        # Dibujar trampas activas
        for trampa in self.trampas:
            if trampa['activa']:
                pos_x = trampa['x'] - camera_x
                pos_y = trampa['y'] - camera_y
                
                if -100 < pos_x < screen.width + 100 and -100 < pos_y < screen.height + 100:
                    pygame.draw.circle(screen.surface, trampa['color'],
                                     (int(pos_x), int(pos_y)), trampa['radio'])
                    pygame.draw.circle(screen.surface, (255, 100, 100),
                                     (int(pos_x), int(pos_y)), trampa['radio'], 3)
        
        # Dibujar checkpoints
        for checkpoint in self.checkpoints:
            pos_x = checkpoint['x'] - camera_x
            pos_y = checkpoint['y'] - camera_y
            
            if -100 < pos_x < screen.width + 100 and -100 < pos_y < screen.height + 100:
                color = (0, 255, 0) if checkpoint['activado'] else (100, 100, 100)
                pygame.draw.circle(screen.surface, color,
                                 (int(pos_x), int(pos_y)), checkpoint['radio'])
                pygame.draw.circle(screen.surface, (200, 200, 200),
                                 (int(pos_x), int(pos_y)), checkpoint['radio'], 3)
        
        # Dibujar puertas cerradas
        for puerta in self.puertas_cerradas:
            if not puerta['abierta']:
                pos_x = puerta['x'] - camera_x
                pos_y = puerta['y'] - camera_y
                
                if -200 < pos_x < screen.width + 200 and -200 < pos_y < screen.height + 200:
                    pygame.draw.rect(screen.surface, (100, 50, 0),
                                   (pos_x, pos_y, puerta['ancho'], puerta['alto']))
                    pygame.draw.rect(screen.surface, (200, 150, 50),
                                   (pos_x, pos_y, puerta['ancho'], puerta['alto']), 3)
                    
                    # Icono de candado
                    font = pygame.font.Font(None, 36)
                    texto = font.render("🔒", True, (255, 215, 0))
                    screen.surface.blit(texto, (pos_x + 30, pos_y - 40))
    
    def obtener_posicion_spawn(self):
        """Retorna la posición de inicio del nivel."""
        return self.spawn_x, self.spawn_y
    
    def actualizar(self, dt):
        """
        Actualiza la lógica del nivel.
        
        Args:
            dt (float): Delta time
        """
        # Por ahora, el nivel 3 no tiene lógica que actualizar cada frame
        pass
