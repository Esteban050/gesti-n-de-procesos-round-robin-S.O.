import pandas as pd  # Usaremos pandas solo para mostrar la tabla final bonita


class ProcesoRR:
    def __init__(self, pid, tiempo_rafaga, tiempo_llegada=0):
        self.pid = pid
        self.tiempo_rafaga = tiempo_rafaga  # Burst Time (Total necesario)
        self.tiempo_restante = tiempo_rafaga  # Lo que le falta por ejecutar
        self.tiempo_llegada = tiempo_llegada  # Arrival Time
        self.tiempo_finalizacion = 0  # Completion Time
        self.tiempo_espera = 0  # Waiting Time
        self.tiempo_retorno = 0  # Turnaround Time


def simulacion_round_robin(lista_procesos, quantum):
    tiempo_actual = 0
    cola_listos = list(lista_procesos)  # Copia para manejar la cola
    gantt_log = []  # Para registrar qué proceso se ejecuta y cuándo

    print(f"--- Iniciando Round Robin (Quantum = {quantum}) ---")

    # Mientras queden procesos con tiempo restante > 0
    # Nota: Esta es una implementación simplificada donde todos llegan en t=0
    # o ya están en la cola.
    while True:
        todos_terminados = True

        for proceso in cola_listos:
            if proceso.tiempo_restante > 0:
                todos_terminados = False

                # Determinamos cuánto tiempo va a ejecutar (Quantum o lo que le falte)
                if proceso.tiempo_restante > quantum:
                    tiempo_ejecucion = quantum
                    tiempo_actual += quantum
                    proceso.tiempo_restante -= quantum
                    print(
                        f"t={tiempo_actual - quantum}: Proceso {proceso.pid} ejecuta {quantum}s (Resta: {proceso.tiempo_restante})")
                else:
                    # El proceso termina en este ciclo
                    tiempo_ejecucion = proceso.tiempo_restante
                    tiempo_actual += tiempo_ejecucion
                    proceso.tiempo_restante = 0
                    proceso.tiempo_finalizacion = tiempo_actual
                    print(
                        f"t={tiempo_actual - tiempo_ejecucion}: Proceso {proceso.pid} ejecuta {tiempo_ejecucion}s y TERMINA")

                # Agregamos al diagrama de Gantt
                gantt_log.append((proceso.pid, tiempo_ejecucion))

        if todos_terminados:
            break

    # --- CÁLCULO DE MÉTRICAS ---
    # Tiempo Retorno (Turnaround) = Finalización - Llegada
    # Tiempo Espera (Waiting) = Retorno - Ráfaga Inicial

    resultados = []
    promedio_espera = 0
    promedio_retorno = 0

    for p in lista_procesos:
        p.tiempo_retorno = p.tiempo_finalizacion - p.tiempo_llegada
        p.tiempo_espera = p.tiempo_retorno - p.tiempo_rafaga

        promedio_espera += p.tiempo_espera
        promedio_retorno += p.tiempo_retorno

        resultados.append({
            "Proceso": p.pid,
            "Ráfaga (Burst)": p.tiempo_rafaga,
            "Finalización": p.tiempo_finalizacion,
            "Retorno (TAT)": p.tiempo_retorno,
            "Espera (WT)": p.tiempo_espera
        })

    n = len(lista_procesos)
    print("\n--- RESULTADOS FINALES ---")
    df = pd.DataFrame(resultados)
    print(df.to_string(index=False))

    print("-" * 30)
    print(f"Tiempo de Espera Promedio: {promedio_espera / n:.2f}")
    print(f"Tiempo de Retorno Promedio: {promedio_retorno / n:.2f}")


# --- EJECUCIÓN DEL EJERCICIO ---
if __name__ == "__main__":
    # Definimos procesos: ID, Tiempo de Ráfaga
    # Asumimos llegada en t=0 para simplificar el cálculo base
    procesos = [
        ProcesoRR("P1", 24),
        ProcesoRR("P2", 3),
        ProcesoRR("P3", 3)
    ]

    quantum_time = 4  # Puedes cambiar este valor para ver cómo afecta
    simulacion_round_robin(procesos, quantum_time)