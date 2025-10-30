# 🎮 Don Lucho - El Juego

Un juego de acción y aventura desarrollado en Python con Pygame Zero.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.6+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 🌟 Características

- ✨ **3 Niveles Únicos**: Bosque, Torre y Laberinto
- 👹 **3 Jefes Finales**: Cada uno con mecánicas únicas
- ⚔️ **Sistema de Combate**: Ataques, daño, defensa y combos
- 🎵 **Música Dinámica**: Se acelera durante el combate
- 📈 **Sistema de Mejoras**: Mejora velocidad y daño cada 5 kills
- 🎯 **Power-ups**: Vida, escudo, velocidad y daño
- 🌊 **Sistema de Oleadas**: Desafíos progresivos
- 🎨 **Animaciones Fluidas**: Correr, atacar, bailar y más

## 🎯 Controles

### Movimiento
- **W / ↑**: Arriba
- **A / ←**: Izquierda
- **S / ↓**: Abajo / Bajar escaleras (Nivel 2)
- **D / →**: Derecha

### Acciones
- **E**: Atacar/Golpear
- **ESPACIO**: Pasar al Nivel 2 (al final del Nivel 1)
- **F**: Entrar a la puerta del Nivel 3 (Nivel 2)
- **Clic Mouse**: Voltear personaje

## 🏰 Niveles

### Nivel 1 - El Bosque 🌲
- Explora de izquierda a derecha
- Enfrenta 3 oleadas de enemigos
- Derrota al jefe final
- Llega al final y presiona ESPACIO

### Nivel 2 - La Torre 🏰
- Sube la torre (bajando por escaleras con S)
- 6 pisos: Sótano → Azotea
- Derrota enemigos en cada piso
- Enfrenta al Gran Burócrata en la azotea
- Entra por la puerta brillante (F)

### Nivel 3 - El Laberinto Oscuro 🌑
- Navega un enorme laberinto
- Encuentra la sala del tesoro
- Enfrenta al Burócrata Supremo
- ¡Efectos épicos en la batalla final!

## 🚀 Instalación

### Requisitos
- Python 3.9 o superior
- pip (gestor de paquetes de Python)

### Pasos

```bash
# Clonar el repositorio
git clone https://github.com/TU_USUARIO/don-lucho.git
cd don-lucho

# Crear entorno virtual
python -m venv juego-env

# Activar entorno virtual
# En Linux/Mac:
source juego-env/bin/activate
# En Windows:
juego-env\Scripts\activate

# Instalar dependencias
pip install pygame pgzero numpy

# Ejecutar el juego
pgzrun intro.py
```

## 📦 Ejecutables

### Linux
```bash
# El ejecutable ya está en dist/DonLucho
cd dist
./DonLucho
```

### Windows
Consulta [CREAR_EXE_WINDOWS.md](CREAR_EXE_WINDOWS.md) para crear el ejecutable `.exe`

## 🛠️ Desarrollo

### Estructura del Proyecto

```
juego/
├── intro.py              # Punto de entrada
├── game_controller.py    # Controlador principal del juego
├── config.py            # Configuración global
├── menu.py              # Menú principal
├── hud.py               # Interfaz de usuario
├── sistema_combate.py   # Lógica de combate
├── musica_juego.py      # Sistema de música
├── camara.py            # Sistema de cámara
├── power_ups.py         # Power-ups
├── personajes/          # Clases de personajes
│   ├── base.py          # Clase base
│   ├── don_lucho.py     # Protagonista
│   ├── enemigos.py      # Enemigos normales
│   ├── jefe_nivel_1.py  # Jefe 1
│   ├── jefe_nivel_2.py  # Jefe 2
│   └── jefe_nivel_3.py  # Jefe 3
├── niveles/             # Niveles del juego
│   ├── nivel_1.py       # Nivel 1
│   ├── nivel_2.py       # Nivel 2
│   └── nivel_3.py       # Nivel 3
├── images/              # Sprites y gráficos
└── songs/               # Música y efectos
```

### Crear Ejecutable

#### Linux:
```bash
pyinstaller DonLucho.spec --clean
```

#### Windows:
```cmd
pyinstaller DonLucho-Windows.spec --clean
```

O usa el script:
```cmd
build_windows.bat
```

## 🎨 Assets

### Imágenes
- Sprites de Don Lucho: `images/don_lucho/`
- Sprites de enemigos: `images/papeleo_andante/`, etc.
- Fondos de niveles: `images/niveles/`

### Música
- Canciones de fondo: `songs/*.mp3`
- Efectos de sonido: `songs/*.wav`

## 🤝 Contribuir

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver `LICENSE` para más detalles.

## 👤 Autor

**Benjamin Heredia**

## 🙏 Agradecimientos

- Pygame Community
- Pygame Zero Documentation
- Todos los que probaron el juego

## 📊 Estadísticas del Proyecto

- **Líneas de código**: ~5000+
- **Archivos Python**: 20+
- **Sprites**: 100+
- **Canciones**: 10+
- **Niveles**: 3
- **Jefes**: 3
- **Tipos de enemigos**: 5+

## 🎮 Capturas

*(Puedes agregar capturas de pantalla aquí)*

## 🔗 Enlaces

- [Documentación de Pygame Zero](https://pygame-zero.readthedocs.io/)
- [Pygame Documentation](https://www.pygame.org/docs/)

---

¡Disfruta jugando Don Lucho! 🎉

