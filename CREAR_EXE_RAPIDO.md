# ⚠️ IMPORTANTE: No se puede crear .EXE en Linux de forma confiable

## El Problema

Estás en **Linux (Fedora)**. PyInstaller crea ejecutables **SOLO** para la plataforma donde se ejecuta:

- ✅ En Linux → Crea ejecutables para Linux
- ❌ En Linux → **NO** puede crear `.exe` para Windows

## ¿Por qué?

Los ejecutables de Windows (`.exe`) necesitan:
- Librerías de Windows (DLL)
- Formato PE (Portable Executable) de Windows
- Dependencias específicas de Windows

PyInstaller empaqueta el código **CON** las librerías del sistema actual (Linux).

## Soluciones REALES

### 1. Usa una PC con Windows (5 minutos)
```
1. Copia la carpeta del juego a Windows
2. Doble clic en: build_windows.bat
3. Listo: dist\DonLucho.exe
```

### 2. Usa GitHub Actions (10 minutos - GRATIS)
```
1. Sube a GitHub
2. Actions compila automáticamente
3. Descarga el .exe
```

### 3. Pide a alguien con Windows
```
1. Envía la carpeta del juego
2. Que ejecute: build_windows.bat
3. Te devuelve el .exe
```

## ¿Y Wine?

Wine puede ejecutar programas de Windows, pero:
- ❌ PyInstaller en Wine es muy inestable
- ❌ Los .exe creados suelen tener errores
- ❌ Faltan DLLs de Pygame/SDL
- ❌ No es confiable para distribución

## Conclusión

**NO hay forma mágica de crear un .exe funcional en Linux.**

Necesitas:
- Una PC/VM con Windows, O
- GitHub Actions (no necesitas Windows), O
- Un amigo con Windows

Lo siento, pero es una limitación técnica real. 😔

