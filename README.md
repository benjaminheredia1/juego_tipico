# 🎮 Don Lucho - El Juego

¡Bienvenido a **Don Lucho**, un juego de acción y aventura desarrollado con Pygame Zero! Acompaña a Don Lucho en su épica travesía a través de tres niveles llenos de enemigos, jefes poderosos y desafíos emocionantes.

---

## 📖 Descripción

**Don Lucho** es un juego de plataformas 2D donde controlas al héroe Don Lucho mientras luchas contra hordas de enemigos burocráticos, exploras niveles expansivos y te enfrentas a jefes épicos. Con animaciones fluidas, combate dinámico y música envolvente, cada nivel ofrece una experiencia única.

### 🌟 Características Principales

- **3 Niveles Únicos**: Desde bosques hasta torres verticales y laberintos oscuros
- **Sistema de Combate**: Golpes, ataques especiales y power-ups
- **Jefes Épicos**: Cada nivel termina con un jefe único con mecánicas especiales
- **Animaciones Detalladas**: Correr, atacar, bailar y más
- **Música Dinámica**: Banda sonora que se adapta a la acción
- **Sistema de Power-Ups**: Aumenta tu vida, daño, velocidad y más
- **HUD Informativo**: Visualiza tu vida, energía, puntos y enemigos derrotados

---

## 🎯 Niveles

### 🌳 **Nivel 1: El Bosque Burocrático**
Atraviesa un extenso bosque lleno de enemigos de papel. Enfrenta oleadas de "Papeleo Andante" y derrota al primer jefe para continuar tu aventura.

### 🏢 **Nivel 2: La Torre Infinita**
Una torre vertical con múltiples pisos. Sube desde el sótano hasta la azotea enfrentando enemigos cada vez más difíciles. Encuentra la puerta secreta para continuar.

### 🌑 **Nivel 3: El Laberinto Oscuro**
Un oscuro laberinto donde te enfrentarás al **Burócrata Supremo**, el jefe final que invoca fantasmas y lanza sellos de destrucción.

---

## 🎮 Controles

### Movimiento
- **W / ↑**: Mover arriba
- **S / ↓**: Mover abajo
- **A / ←**: Mover izquierda
- **D / →**: Mover derecha

### Acciones
- **E**: Atacar (puñetazo)
- **Click Izquierdo**: Voltear/interactuar
- **SPACE**: Avanzar al siguiente nivel (cuando esté disponible)
- **F**: Entrar por puertas especiales

### Menú
- **SPACE**: Iniciar juego desde el menú

---

## 🚀 Cómo Jugar

### En Linux

#### Opción 1: Ejecutable (Recomendado)
1. Descarga el ejecutable desde la carpeta `dist/`
2. Dale permisos de ejecución:
   ```bash
   chmod +x dist/DonLucho
   ```
3. Ejecuta:
   ```bash
   ./dist/DonLucho
   ```

#### Opción 2: Desde el código fuente
1. Instala Python 3.8 o superior
2. Crea un entorno virtual:
   ```bash
   python3 -m venv juego-env
   source juego-env/bin/activate
   ```
3. Instala las dependencias:
   ```bash
   pip install pygame pgzero numpy
   ```
4. Ejecuta el juego:
   ```bash
   pgzrun intro.py
   ```

### En Windows

#### Descargar el Ejecutable
1. Ve a [GitHub Actions](https://github.com/benjaminheredia1/juego_tipico/actions)
2. Click en el workflow más reciente con ✅
3. Descarga: **DonLucho-Windows-Executable.zip**
4. Descomprime el archivo
5. Abre la carpeta `DonLucho`
6. Doble click en `DonLucho.exe`
7. **¡A jugar!**

#### Compilar desde el código (Alternativa)
1. Instala Python 3.9
2. Ejecuta `build_windows.bat`
3. El ejecutable estará en `dist/DonLucho/DonLucho.exe`

---

## 📦 Requisitos del Sistema

### Mínimos
- **SO**: Windows 10 / Linux (Ubuntu 20.04+, Fedora 35+)
- **RAM**: 2 GB
- **Procesador**: Intel Core i3 o equivalente
- **Gráficos**: Cualquier GPU con soporte OpenGL 2.0+
- **Disco**: 500 MB de espacio libre

### Recomendados
- **RAM**: 4 GB
- **Procesador**: Intel Core i5 o superior
- **Gráficos**: GPU dedicada

---

## 🛠️ Tecnologías Utilizadas

- **Python 3.13**: Lenguaje de programación principal
- **Pygame Zero**: Framework de juegos simplificado
- **Pygame**: Biblioteca de gráficos y sonido
- **NumPy**: Cálculos matemáticos
- **PyInstaller**: Creación de ejecutables

---

## 📂 Estructura del Proyecto

```
juego/
├── intro.py                 # Punto de entrada del juego
├── game_controller.py       # Controlador principal del juego
├── config.py                # Configuración global
├── personajes/              # Clases de personajes
│   ├── base.py              # Clase base Personaje
│   ├── don_lucho.py         # Protagonista
│   ├── enemigos.py          # Enemigos básicos
│   ├── jefe_nivel_1.py      # Jefe del nivel 1
│   ├── jefe_nivel_2.py      # Jefe del nivel 2
│   └── jefe_nivel_3.py      # Jefe del nivel 3
├── niveles/                 # Definición de niveles
│   ├── nivel_1.py
│   ├── nivel_2.py
│   └── nivel_3.py
├── images/                  # Sprites y gráficos
├── songs/                   # Música y efectos de sonido
├── sistema_combate.py       # Sistema de combate
├── gestor_enemigos.py       # Gestión de enemigos
├── hud.py                   # Interfaz de usuario
├── menu.py                  # Menú principal
└── musica_juego.py          # Sistema de música
```

---

## 🎨 Créditos

### Desarrollo
- **Programación**: Benjamin Heredia
- **Diseño de Juego**: Benjamin Heredia
- **Arte y Sprites**: Proporcionados por el proyecto

### Música
- Folklore boliviano (varios artistas)
- Música épica para jefes

---

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

---

## 🐛 Reportar Problemas

Si encuentras algún bug o tienes sugerencias:
1. Abre un [Issue en GitHub](https://github.com/benjaminheredia1/juego_tipico/issues)
2. Describe el problema detalladamente
3. Incluye capturas de pantalla si es posible

---

## 🎉 ¡Disfruta el Juego!

**Don Lucho** te espera para una aventura épica. ¿Podrás derrotar al Burócrata Supremo y restaurar el orden?

¡Buena suerte, héroe! 🦸‍♂️✨

---

## 🔗 Enlaces Útiles

- **Repositorio**: https://github.com/benjaminheredia1/juego_tipico
- **Pygame Zero Docs**: https://pygame-zero.readthedocs.io/
- **Python**: https://www.python.org/

---

**Versión**: 1.0.0  
**Última actualización**: Octubre 2025
