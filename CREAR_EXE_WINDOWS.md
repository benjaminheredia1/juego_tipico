# 🪟 Crear Ejecutable .EXE para Windows

## ⚠️ IMPORTANTE
Estás en **Linux**. Para crear un `.exe` necesitas compilar en **Windows**.

## 🚀 Método 1: GitHub Actions (RECOMENDADO - Automático)

### Pasos:

1. **Sube tu proyecto a GitHub:**
   ```bash
   cd /home/benjaminheredia/Documentos/Desarrollo\ de\ videojuegos/juego
   git init
   git add .
   git commit -m "Don Lucho - Juego completo"
   git remote add origin https://github.com/TU_USUARIO/don-lucho.git
   git push -u origin main
   ```

2. **GitHub Actions compilará automáticamente:**
   - Ve a tu repositorio en GitHub
   - Click en "Actions"
   - Verás "Build Windows Executable"
   - Click en "Run workflow"
   - Espera 5-10 minutos

3. **Descarga el .exe:**
   - Ve a la pestaña "Actions"
   - Click en el workflow completado
   - Descarga "DonLucho-Windows"
   - ¡Listo! Tienes tu `DonLucho.exe`

---

## 🖥️ Método 2: Compilar en Windows (Manual)

### Requisitos:
- Computadora con Windows
- Python 3.9 o superior

### Pasos:

#### 1. Instalar Python en Windows

1. Descarga Python: https://www.python.org/downloads/
2. Durante la instalación:
   - ✅ Marca **"Add Python to PATH"**
   - Click "Install Now"

#### 2. Copiar el Proyecto

Copia toda esta carpeta a tu computadora Windows:
```
juego/
├── intro.py
├── images/
├── songs/
├── personajes/
├── niveles/
├── *.py
├── DonLucho-Windows.spec
└── build_windows.bat
```

#### 3. Opción A: Usar el Script BAT (Fácil)

1. Abre la carpeta del juego en Windows
2. Haz **doble clic** en `build_windows.bat`
3. Espera a que termine
4. El `.exe` estará en `dist\DonLucho.exe`

#### 4. Opción B: Manual (PowerShell)

```powershell
# Abrir PowerShell en la carpeta del juego

# Crear entorno virtual
python -m venv juego-env
juego-env\Scripts\Activate.ps1

# Instalar dependencias
pip install pygame pgzero numpy pyinstaller

# Crear ejecutable
pyinstaller DonLucho-Windows.spec --clean

# El .exe estará en dist\DonLucho.exe
```

---

## 🔧 Método 3: Usar Wine en Linux (Avanzado)

**No recomendado** - Es complicado y propenso a errores.

```bash
# Instalar Wine
sudo dnf install wine

# Descargar Python para Windows
wget https://www.python.org/ftp/python/3.9.13/python-3.9.13-amd64.exe

# Instalar Python en Wine
wine python-3.9.13-amd64.exe

# Instalar PyInstaller en Wine
wine python -m pip install pygame pgzero numpy pyinstaller

# Compilar
wine pyinstaller DonLucho-Windows.spec --clean
```

---

## 💾 Método 4: Máquina Virtual

1. Instala **VirtualBox** o **VMware**
2. Crea una VM con Windows 10/11
3. Copia el proyecto a la VM
4. Sigue los pasos del **Método 2**

---

## 📦 ¿Qué Archivos Copiar a Windows?

### Archivos Esenciales:
```
✅ intro.py
✅ game_controller.py
✅ config.py
✅ hud.py
✅ sistema_combate.py
✅ musica_juego.py
✅ camara.py
✅ power_ups.py
✅ spawn_manager.py
✅ gestor_enemigos.py
✅ gestor_enemigos_nivel_2.py
✅ sistema_oleadas.py
✅ menu.py
✅ personajes/ (carpeta completa)
✅ niveles/ (carpeta completa)
✅ images/ (carpeta completa)
✅ songs/ (carpeta completa)
✅ DonLucho-Windows.spec
✅ build_windows.bat
```

### NO Copiar:
```
❌ juego-env/ (se creará en Windows)
❌ build/ (archivos temporales)
❌ dist/ (el .exe de Linux no funciona en Windows)
❌ __pycache__/ (archivos temporales)
❌ *.pyc (archivos compilados)
```

---

## 🎯 Tamaño del .EXE

El ejecutable de Windows será aproximadamente:
- **60-80 MB** con todo incluido
- Incluye Python, Pygame, NumPy, imágenes y música

---

## ✅ Verificar el .EXE

Una vez creado:

1. Ve a la carpeta `dist\`
2. Encontrarás `DonLucho.exe`
3. Haz **doble clic** para jugar
4. ¡No necesita Python instalado!

---

## 🐛 Problemas Comunes

### Error: "Python no está en PATH"
**Solución:** Reinstala Python marcando "Add Python to PATH"

### Error: "No module named pygame"
**Solución:** 
```bash
pip install pygame pgzero numpy
```

### El .exe no inicia
**Solución:** 
- Ejecuta desde CMD para ver errores:
  ```cmd
  cd dist
  DonLucho.exe
  ```

### Falta audio
**Solución:** Verifica que la carpeta `songs/` esté incluida

---

## 📝 Comandos Rápidos

### Windows PowerShell:
```powershell
# Todo en uno
python -m venv juego-env; juego-env\Scripts\Activate.ps1; pip install pygame pgzero numpy pyinstaller; pyinstaller DonLucho-Windows.spec --clean
```

### Windows CMD:
```cmd
python -m venv juego-env && juego-env\Scripts\activate.bat && pip install pygame pgzero numpy pyinstaller && pyinstaller DonLucho-Windows.spec --clean
```

---

## 🎉 ¡Listo!

Una vez tengas el `.exe`:
- ✅ Funciona en cualquier Windows (7, 8, 10, 11)
- ✅ No necesita Python instalado
- ✅ Incluye todo (código, imágenes, música)
- ✅ Listo para distribuir

---

## 🔗 Enlaces Útiles

- Python Windows: https://www.python.org/downloads/
- PyInstaller Docs: https://pyinstaller.org/
- Pygame: https://www.pygame.org/
- GitHub Actions: https://github.com/features/actions

---

## 💡 Recomendación Final

**Método 1 (GitHub Actions)** es el más fácil:
1. No necesitas Windows
2. Es automático
3. Puedes compilar para Windows y Linux simultáneamente

Si no tienes acceso a Windows, ¡usa GitHub Actions! 🚀

