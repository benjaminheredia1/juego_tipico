"""
Nivel 1 del juego.
Contiene la configuración y lógica específica del primer nivel.
"""

from pgzero.builtins import Actor


class Nivel1:
    """
    Clase que maneja el primer nivel del juego.
    """
    
    def __init__(self):
        """Inicializa el nivel 1."""
        self.nombre = "Nivel 1"
        self.completado = False
        
        # Inicialización tardía del fondo (se cargará en el primer draw)
        self.fondo = None
        self.fondo_inicializado = False
        
        # Sistema de cámara
        self.camera_x = 0  # Desplazamiento horizontal de la cámara
        self.camera_y = 0  # Desplazamiento vertical de la cámara
        
        # Dimensiones del nivel (tamaño de la imagen de fondo)
        # Nivel más corto - 5 veces más grande que la pantalla
        self.nivel_ancho = 9000  # Ancho del mundo del nivel (mucho más corto)
        self.nivel_alto = 3000   # Alto del mundo del nivel
        
        # Factor de escala para la imagen
        self.escala = 0.65  # Escalar la imagen al 65% para mejor calidad
        
        # Sistema de biomas múltiples (ahora más cortos)
        self.biomas = [
            {'nombre': 'bosque', 'x_inicio': 0, 'x_fin': 3000, 'imagen': 'niveles/nivel_1/nivel_1_01'},
            {'nombre': 'ciudad', 'x_inicio': 3000, 'x_fin': 6000, 'imagen': 'niveles/nivel_1/nivel_1_01'},
            {'nombre': 'final', 'x_inicio': 6000, 'x_fin': 9000, 'imagen': 'niveles/nivel_1/nivel_1_01'}
        ]
        self.bioma_actual = None
        self.fondos_cargados = {}
        
        # Objetivos del nivel
        self.objetivo = "Explora el nivel y derrota a todos los enemigos"
        self.enemigos_derrotados = 0
        self.enemigos_totales = 0  # Se configurará cuando agregues enemigos
    
    def _inicializar_fondo(self):
        """Inicializa el fondo del nivel (llamado la primera vez que se dibuja)."""
        if not self.fondo_inicializado:
            import pygame
            
            # Cargar todos los biomas
            for bioma in self.biomas:
                try:
                    actor = Actor(bioma['imagen'])
                    # Escalar la imagen
                    ancho_escalado = int(actor.width * self.escala)
                    alto_escalado = int(actor.height * self.escala)
                    actor._surf = pygame.transform.smoothscale(actor._surf, (ancho_escalado, alto_escalado))
                    actor._update_pos()
                    self.fondos_cargados[bioma['nombre']] = actor
                except:
                    print(f"⚠️ No se pudo cargar bioma {bioma['nombre']}")
            
            # Usar el primer bioma como fallback
            if self.fondos_cargados:
                primer_bioma = list(self.fondos_cargados.values())[0]
                self.tile_ancho = primer_bioma.width
                self.tile_alto = primer_bioma.height
            
            self.fondo_inicializado = True
    
    def _obtener_bioma_actual(self, camera_x):
        """
        Determina qué bioma mostrar según la posición de la cámara.
        
        Args:
            camera_x (float): Posición X de la cámara
            
        Returns:
            Actor: Fondo del bioma actual
        """
        for bioma in self.biomas:
            if bioma['x_inicio'] <= camera_x <= bioma['x_fin']:
                if bioma['nombre'] != self.bioma_actual:
                    self.bioma_actual = bioma['nombre']
                    print(f"🌍 Entrando a bioma: {bioma['nombre'].upper()}")
                return self.fondos_cargados.get(bioma['nombre'])
        
        # Fallback al primer bioma
        return list(self.fondos_cargados.values())[0] if self.fondos_cargados else None
    
    def actualizar_camara(self, personaje_x, personaje_y, pantalla_ancho, pantalla_alto):
        """
        Actualiza la posición de la cámara para seguir al personaje.
        
        Args:
            personaje_x (float): Posición X del personaje en el mundo
            personaje_y (float): Posición Y del personaje en el mundo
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
        # Verificar si el nivel está completado
        if self.enemigos_totales > 0 and self.enemigos_derrotados >= self.enemigos_totales:
            self.completado = True
    
    def dibujar(self, screen, camera_x=0, camera_y=0):
        """
        Dibuja el nivel en la pantalla con desplazamiento de cámara.
        
        Args:
            screen: Superficie de Pygame Zero
            camera_x (float): Desplazamiento horizontal de la cámara
            camera_y (float): Desplazamiento vertical de la cámara
        """
        # Inicializar el fondo si es necesario
        self._inicializar_fondo()
        
        # Obtener el bioma actual según la posición
        fondo_actual = self._obtener_bioma_actual(camera_x)
        
        # Dibujar el fondo repetido (tiling) para cubrir toda la pantalla
        if fondo_actual:
            import pygame
            fondo_surface = fondo_actual._surf
            
            # Calcular qué tiles son visibles en la pantalla actual
            inicio_x = int(camera_x // self.tile_ancho) * self.tile_ancho
            inicio_y = int(camera_y // self.tile_alto) * self.tile_alto
            
            # Dibujar tiles suficientes para cubrir la pantalla
            y = inicio_y
            while y < camera_y + screen.height + self.tile_alto:
                x = inicio_x
                while x < camera_x + screen.width + self.tile_ancho:
                    # Calcular posición en pantalla
                    pantalla_x = x - camera_x
                    pantalla_y = y - camera_y
                    
                    # Dibujar el tile
                    screen.blit(fondo_surface, (pantalla_x, pantalla_y))
                    
                    x += self.tile_ancho
                y += self.tile_alto
        
        # Opcional: Dibujar información del nivel
        # screen.draw.text(self.nombre, (10, 10), color='white', fontsize=30)
        # screen.draw.text(self.objetivo, (10, 50), color='white', fontsize=20)
    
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
