"""
Script para crear un ejecutable del juego Don Lucho.
Usa PyInstaller para empaquetar todo el juego en un .exe
"""

import os
import subprocess
import sys

def build_executable():
    """Construye el ejecutable del juego."""
    
    print("🎮 Construyendo ejecutable de Don Lucho...")
    print("=" * 50)
    
    # Comando de PyInstaller
    command = [
        'pyinstaller',
        '--name=DonLucho',  # Nombre del ejecutable
        '--onefile',  # Un solo archivo
        '--windowed',  # Sin consola (para juegos)
        '--icon=images/don_lucho/donlucho_01.png',  # Ícono (si existe)
        '--add-data=images:images',  # Incluir carpeta de imágenes
        '--add-data=songs:songs',  # Incluir carpeta de música
        '--hidden-import=pygame',
        '--hidden-import=pgzero',
        '--hidden-import=numpy',
        'intro.py'  # Archivo principal
    ]
    
    # Ejecutar PyInstaller
    try:
        print(f"Ejecutando: {' '.join(command)}")
        print()
        subprocess.run(command, check=True)
        print()
        print("=" * 50)
        print("✅ ¡Ejecutable creado exitosamente!")
        print(f"📁 Ubicación: dist/DonLucho.exe")
        print("=" * 50)
    except subprocess.CalledProcessError as e:
        print()
        print("=" * 50)
        print(f"❌ Error al crear el ejecutable: {e}")
        print("=" * 50)
        sys.exit(1)
    except FileNotFoundError:
        print()
        print("=" * 50)
        print("❌ PyInstaller no está instalado.")
        print("Instálalo con: pip install pyinstaller")
        print("=" * 50)
        sys.exit(1)

if __name__ == "__main__":
    # Cambiar al directorio del juego
    game_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(game_dir)
    
    print(f"📂 Directorio de trabajo: {game_dir}")
    print()
    
    # Construir el ejecutable
    build_executable()

