# 2. Clase que representa un Proceso individual
from Estado import Estado


class Proceso:
    def __init__(self, pid):
        self.pid = pid
        self.estado = Estado.NUEVO
        self.historial = []  # Para guardar el registro de transiciones
        self.registrar_transicion(Estado.NUEVO)

    def registrar_transicion(self, nuevo_estado):
        """Guarda el cambio de estado con una marca de tiempo simulada."""
        transicion = f"Proceso[{self.pid}]: {self.estado.value} -> {nuevo_estado.value}"
        # Si es la primera vez (creación), el mensaje es diferente
        if self.estado == nuevo_estado and nuevo_estado == Estado.NUEVO:
            transicion = f"Proceso[{self.pid}]: Creado en estado NUEVO"

        self.estado = nuevo_estado
        self.historial.append(transicion)
        print(transicion)  # Imprime en tiempo real