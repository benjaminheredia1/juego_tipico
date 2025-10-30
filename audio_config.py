"""
Módulo de configuración de audio para el juego.
Maneja la inicialización correcta de pygame.mixer con diferentes backends.
"""

import pygame
import os


def inicializar_audio(frequency=44100):
    """
    Inicializa pygame.mixer con el backend de audio apropiado.
    
    Args:
        frequency (int): Frecuencia de muestreo (Hz)
        
    Returns:
        bool: True si se inicializó correctamente
    """
    # Probar diferentes drivers de audio en orden de preferencia
    drivers = ['pulseaudio', 'pipewire', 'alsa', 'dsp']
    
    for driver in drivers:
        try:
            # Configurar variable de entorno para el driver SDL
            os.environ['SDL_AUDIODRIVER'] = driver
            
            # Intentar inicializar con el driver actual
            pygame.mixer.quit()  # Cerrar cualquier inicialización previa
            pygame.mixer.init(
                frequency=frequency,
                size=-16,
                channels=2,
                buffer=512
            )
            
            print(f"✅ Audio inicializado correctamente con driver: {driver}")
            return True
            
        except Exception as e:
            print(f"❌ No se pudo inicializar con {driver}: {e}")
            continue
    
    # Si ningún driver funcionó, intentar sin especificar driver
    try:
        os.environ.pop('SDL_AUDIODRIVER', None)
        pygame.mixer.quit()
        pygame.mixer.init(
            frequency=frequency,
            size=-16,
            channels=2,
            buffer=512
        )
        print("✅ Audio inicializado con driver por defecto")
        return True
    except Exception as e:
        print(f"❌ Error fatal al inicializar audio: {e}")
        return False


def reiniciar_audio(frequency=44100):
    """
    Reinicia pygame.mixer con una nueva frecuencia.
    
    Args:
        frequency (int): Nueva frecuencia de muestreo
        
    Returns:
        bool: True si se reinició correctamente
    """
    try:
        pygame.mixer.quit()
        pygame.mixer.init(
            frequency=frequency,
            size=-16,
            channels=2,
            buffer=512
        )
        return True
    except Exception as e:
        print(f"❌ Error al reiniciar audio: {e}")
        return False
