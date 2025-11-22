# 3. Clase que actúa como el Sistema Operativo (Scheduler simple)
import random
import time
from collections import deque
from Estado import Estado
from Proceso import Proceso


class SimuladorOS:
    def __init__(self):
        self.cola_listos = deque()
        self.cola_esperando = deque()  # Simula cola de I/O
        self.procesos_terminados = []
        self.cpu = None  # Ningún proceso en CPU al inicio

    def crear_proceso(self, pid):
        p = Proceso(pid)
        self.admitir_proceso(p)

    def admitir_proceso(self, proceso):
        """Transición: Nuevo -> Listo"""
        proceso.registrar_transicion(Estado.LISTO)
        self.cola_listos.append(proceso)
        self.planificar()

    def planificar(self):
        """Decide qué proceso pasa a CPU (Dispatcher)."""
        # Si la CPU está libre y hay procesos listos
        if self.cpu is None and self.cola_listos:
            proceso = self.cola_listos.popleft()
            self.asignar_cpu(proceso)

    def asignar_cpu(self, proceso):
        """Transición: Listo -> Ejecutando"""
        self.cpu = proceso
        proceso.registrar_transicion(Estado.EJECUTANDO)
        self.simular_ejecucion(proceso)

    def simular_ejecucion(self, proceso):
        """Simula comportamiento aleatorio: Terminar, Esperar I/O o Timeout"""
        accion = random.choice(['terminar', 'esperar_io', 'timeout'])
        time.sleep(1)  # Pausa para visualizar mejor la ejecución

        if accion == 'terminar':
            self.terminar_proceso(proceso)
        elif accion == 'esperar_io':
            self.bloquear_proceso(proceso)
        elif accion == 'timeout':
            self.interrumpir_proceso(proceso)

    def terminar_proceso(self, proceso):
        """Transición: Ejecutando -> Terminado"""
        proceso.registrar_transicion(Estado.TERMINADO)
        self.procesos_terminados.append(proceso)
        self.cpu = None
        self.planificar()  # Llamar al siguiente

    def bloquear_proceso(self, proceso):
        """Transición: Ejecutando -> Esperando"""
        proceso.registrar_transicion(Estado.ESPERANDO)
        self.cola_esperando.append(proceso)
        self.cpu = None
        self.planificar()  # La CPU queda libre para otro

        # Simulación: Evento de I/O completado rápidamente
        self.desbloquear_proceso(proceso)

    def desbloquear_proceso(self, proceso):
        """Transición: Esperando -> Listo"""
        # En la vida real esto pasa tras una interrupción, aquí lo forzamos
        if proceso in self.cola_esperando:
            self.cola_esperando.remove(proceso)
            proceso.registrar_transicion(Estado.LISTO)
            self.cola_listos.append(proceso)
            # Nota: No llamamos a planificar() aquí inmediatamente si la CPU está ocupada,
            # pero si está libre, el scheduler lo tomará.
            if self.cpu is None:
                self.planificar()

    def interrumpir_proceso(self, proceso):
        """Transición: Ejecutando -> Listo (Por fin de Quantum/Timeout)"""
        proceso.registrar_transicion(Estado.LISTO)
        self.cola_listos.append(proceso)
        self.cpu = None
        self.planificar()


# --- BLOQUE PRINCIPAL DE EJECUCIÓN ---
if __name__ == "__main__":
    print("--- INICIANDO SIMULACIÓN DE GESTIÓN DE PROCESOS ---")
    sistema = SimuladorOS()

    # Creamos 3 procesos para ver cómo compiten y cambian de estado
    nombres_procesos = [101, 102, 103]

    for pid in nombres_procesos:
        sistema.crear_proceso(pid)
        time.sleep(0.5)  # Pequeña pausa entre creación de procesos

    # Como el flujo es automático (recursivo en 'simular_ejecucion'),
    # el programa correrá hasta que todos terminen o la recursión pare.
    # Para efectos de visualización simple, el script imprimirá el flujo.