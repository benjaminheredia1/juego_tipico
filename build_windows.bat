@echo off
REM Script para crear ejecutable de Don Lucho en Windows

echo ========================================
echo  Don Lucho - Build para Windows
echo ========================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado
    echo Descargalo desde: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/5] Python encontrado
echo.

REM Crear entorno virtual si no existe
if not exist "juego-env" (
    echo [2/5] Creando entorno virtual...
    python -m venv juego-env
) else (
    echo [2/5] Entorno virtual ya existe
)
echo.

REM Activar entorno virtual
echo [3/5] Activando entorno virtual...
call juego-env\Scripts\activate.bat
echo.

REM Instalar dependencias
echo [4/5] Instalando dependencias...
pip install pygame pgzero numpy pyinstaller
echo.

REM Crear ejecutable
echo [5/5] Creando ejecutable...
pyinstaller DonLucho-Windows.spec --clean
echo.

echo ========================================
echo  Build completado!
echo ========================================
echo.
echo Ejecutable creado en: dist\DonLucho.exe
echo.

pause

