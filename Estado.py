# 1. Definimos los Estados usando un Enum para mayor claridad
from enum import Enum
class Estado(Enum):
    NUEVO = "NUEVO"
    LISTO = "LISTO"
    EJECUTANDO = "EJECUTANDO"
    ESPERANDO = "ESPERANDO"
    TERMINADO = "TERMINADO"