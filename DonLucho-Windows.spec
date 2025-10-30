# -*- mode: python ; coding: utf-8 -*-
"""
Archivo de especificación de PyInstaller para Don Lucho - WINDOWS
Usar este archivo cuando compiles en Windows
"""

import sys
from pathlib import Path

# Directorio base del proyecto
base_dir = Path('.').absolute()

# Recolectar todos los archivos de datos
# En Windows usa ; como separador en lugar de :
datas = [
    ('images', 'images'),
    ('songs', 'songs'),
]

# Módulos ocultos necesarios
hiddenimports = [
    'pygame',
    'pgzero',
    'pgzero.builtins',
    'pgzero.runner',
    'pgzero.game',
    'pgzero.screen',
    'pgzero.actor',
    'pgzero.clock',
    'pgzero.keyboard',
    'pgzero.rect',
    'pgzero.loaders',
    'numpy',
    'numpy.core',
    'numpy.core._multiarray_umath',
]

a = Analysis(
    ['intro.py'],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='DonLucho',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Sin consola para juegos
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,  # Puedes agregar un .ico aquí si lo tienes
)

