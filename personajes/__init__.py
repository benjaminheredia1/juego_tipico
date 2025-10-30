"""
Módulo de personajes del juego.
Contiene las clases base y específicas para todos los personajes.
"""

from .base import Personaje
from .don_lucho import DonLucho
from .enemigos import Enemigo, PapeleoAndante, MiniBoss, EnemigoRapido, EnemigoTanque, EnemigoVolador, EnemigoDistancia, Engrapadora
from .jefe_nivel_1 import JefeNivel1, Proyectil
from .jefe_nivel_2 import JefeNivel2
from .jefe_nivel_3 import JefeNivel3

__all__ = [
    'Personaje', 'DonLucho', 
    'Enemigo', 'PapeleoAndante', 'MiniBoss', 'EnemigoRapido', 'EnemigoTanque',
    'EnemigoVolador', 'EnemigoDistancia', 'Engrapadora',
    'JefeNivel1', 'Proyectil', 'JefeNivel2', 'JefeNivel3'
]