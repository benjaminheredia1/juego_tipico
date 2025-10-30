# 🎮 Don Lucho - El Juego

## ✅ Ejecutable Creado

El ejecutable del juego se ha creado exitosamente en:

```
dist/DonLucho
```

## 🚀 Cómo Ejecutar

### En Linux:

```bash
cd dist
./DonLucho
```

O simplemente haz doble clic en el archivo `DonLucho` en el explorador de archivos.

### Para Windows (.exe):

**Nota:** El ejecutable actual es para Linux. Para crear un .exe para Windows necesitas:

1. Estar en una máquina Windows
2. Instalar Python y las dependencias
3. Ejecutar PyInstaller en Windows

## 📁 Estructura del Ejecutable

El ejecutable incluye:
- ✅ Todas las imágenes (`images/`)
- ✅ Todas las canciones (`songs/`)
- ✅ Todo el código del juego
- ✅ Librerías necesarias (Pygame, Pygame Zero, NumPy)

## 🎯 Controles del Juego

### Movimiento:
- **W/↑** - Arriba (solo en nivel con movimiento libre)
- **A/←** - Izquierda
- **S/↓** - Abajo / Bajar escaleras (Nivel 2)
- **D/→** - Derecha

### Acciones:
- **E** - Atacar/Golpear
- **ESPACIO** - Pasar al Nivel 2 (al final del Nivel 1)
- **F** - Entrar a la puerta del Nivel 3 (Nivel 2)
- **Clic Mouse** - Voltear personaje

## 🏰 Niveles

### Nivel 1 - El Bosque
- Explora de izquierda a derecha
- Derrota enemigos y oleadas
- Derrota al jefe final
- Ve al final del nivel y presiona ESPACIO

### Nivel 2 - La Torre
- Sube la torre bajando por las escaleras (tecla S)
- Llega a la azotea (último piso)
- Derrota al jefe
- Entra por la puerta brillante (tecla F)

### Nivel 3 - El Laberinto Oscuro
- Navega por el laberinto
- Encuentra al Burócrata Supremo
- ¡Derrótalo para ganar!

## 📊 Tamaño del Ejecutable

El ejecutable es de aproximadamente **20-30 MB** debido a que incluye:
- Pygame y sus librerías SDL
- NumPy
- Todas las imágenes y música

## 🔧 Recompilar el Ejecutable

Si necesitas recompilar el ejecutable después de hacer cambios:

```bash
cd /home/benjaminheredia/Documentos/Desarrollo\ de\ videojuegos/juego
source juego-env/bin/activate
pyinstaller DonLucho.spec --clean
```

## 🐛 Solución de Problemas

### El ejecutable no inicia:
- Verifica que tengas permisos de ejecución: `chmod +x dist/DonLucho`
- Ejecuta desde la terminal para ver mensajes de error

### Faltan archivos:
- Asegúrate de que las carpetas `images/` y `songs/` estén en el mismo directorio que el código fuente al compilar

### Audio no funciona:
- Verifica que las carpetas de audio estén incluidas
- Asegúrate de tener los controladores de audio instalados

## 📝 Notas

- El ejecutable es **standalone** (no necesita Python instalado)
- **No necesita** el entorno virtual para ejecutarse
- Incluye todas las dependencias necesarias
- Es específico para la plataforma (Linux en este caso)

## 🎉 ¡Disfruta el Juego!

¡Gracias por jugar Don Lucho - El Juego!

