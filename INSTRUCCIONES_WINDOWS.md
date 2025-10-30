# 🎮 Cómo Crear el .EXE para Windows

## ⚠️ Importante

El ejecutable actual (`dist/DonLucho`) es para **Linux**.

Para crear un `.exe` que funcione en **Windows**, necesitas:

## 🪟 Pasos para Windows

### 1. Tener una computadora con Windows

PyInstaller crea ejecutables **específicos de la plataforma**:
- En Linux → Crea ejecutables para Linux
- En Windows → Crea ejecutables para Windows (.exe)

### 2. Instalar Python en Windows

1. Descarga Python desde: https://www.python.org/downloads/
2. Durante la instalación, marca "Add Python to PATH"
3. Instala Python 3.9 o superior

### 3. Copiar el Proyecto a Windows

Copia toda la carpeta del juego a tu computadora Windows:
```
juego/
├── intro.py
├── images/
├── songs/
├── personajes/
├── niveles/
├── *.py (todos los archivos Python)
└── DonLucho.spec
```

### 4. Crear Entorno Virtual en Windows

Abre PowerShell o CMD en la carpeta del juego:

```bash
python -m venv juego-env
juego-env\Scripts\activate
```

### 5. Instalar Dependencias

```bash
pip install pygame pgzero numpy pyinstaller
```

### 6. Crear el .EXE

```bash
pyinstaller DonLucho.spec --clean
```

O usa el comando manual:

```bash
pyinstaller --name=DonLucho --onefile --windowed --add-data="images;images" --add-data="songs;songs" intro.py
```

### 7. Encontrar el .EXE

El ejecutable estará en:
```
dist\DonLucho.exe
```

## 🎯 Alternativa: CrossCompile (No Recomendado)

Es posible usar Wine o máquinas virtuales, pero es más complicado y propenso a errores.

## 📦 Distribución

Una vez tengas el `.exe`, puedes:

1. **Distribuir solo el .exe** (ya incluye todo)
2. **O crear un instalador** con:
   - NSIS (Nullsoft Scriptable Install System)
   - Inno Setup
   - WiX Toolset

## 🔍 Verificar el .EXE

En Windows, simplemente haz doble clic en `DonLucho.exe` para jugar.

## 💡 Consejo

Si no tienes acceso a Windows, puedes:

1. **Usar una máquina virtual**:
   - VirtualBox con Windows
   - VMware
   
2. **Usar servicios en la nube**:
   - GitHub Actions (CI/CD)
   - Azure Pipelines

3. **Pedir a alguien con Windows** que compile el proyecto por ti

## 📝 Ejemplo de GitHub Actions

Puedes crear un workflow que compile automáticamente en Windows:

```yaml
# .github/workflows/build-windows.yml
name: Build Windows EXE

on: [push]

jobs:
  build:
    runs-on: windows-latest
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      - run: pip install pygame pgzero numpy pyinstaller
      - run: pyinstaller DonLucho.spec
      - uses: actions/upload-artifact@v2
        with:
          name: DonLucho-Windows
          path: dist/DonLucho.exe
```

## 🎉 ¡Listo!

Una vez tengas el `.exe`, cualquier persona con Windows podrá jugar sin instalar Python.

