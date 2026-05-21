from sys import stdin
from enum import Enum


class Estado(Enum):
    PENDIENTE = "pendiente"
    EN_PROCESO = "en_proceso"
    COMPLETADA = "completada"


class Prioridad(Enum):
    BAJA = "baja"
    MEDIA = "media"
    ALTA = "alta"


class Tarea:

    def __init__(
        self,
        id_tarea,
        nombre,
        persona,
        prioridad,
        tiempo,
        proyecto
    ):

        self.id = id_tarea
        self.nombre = nombre
        self.persona = persona
        self.prioridad = prioridad
        self.tiempo = tiempo
        self.proyecto = proyecto

        self.estado = Estado.PENDIENTE
        self.dependencias = []

    def agregar_dependencia(self, tarea):
        self.dependencias.append(tarea)

    def puede_iniciarse(self):

        for dep in self.dependencias:

            if dep.estado != Estado.COMPLETADA:
                return False

        return True

    def iniciar(self):

        if self.puede_iniciarse():
            self.estado = Estado.EN_PROCESO
            return True

        return False

    def completar(self):
        self.estado = Estado.COMPLETADA

    def __str__(self):

        deps = []

        for d in self.dependencias:
            deps.append(d.id)

        return (
            f"{self.id} | "
            f"{self.nombre} | "
            f"{self.persona} | "
            f"{self.estado.value} | "
            f"Deps: {deps}"
        )


class Proyecto:

    def __init__(self, nombre):

        self.nombre = nombre
        self.tareas = []

    def agregar_tarea(self, tarea):
        self.tareas.append(tarea)

    def progreso(self):

        if len(self.tareas) == 0:
            return 0

        completadas = 0

        for t in self.tareas:

            if t.estado == Estado.COMPLETADA:
                completadas += 1

        return (completadas / len(self.tareas)) * 100


class TaskFlow:

    def __init__(self):

        self.proyectos = {}
        self.tareas = {}

    def crear_proyecto(self, nombre):

        if nombre not in self.proyectos:
            self.proyectos[nombre] = Proyecto(nombre)

    def crear_tarea(
        self,
        id_tarea,
        nombre,
        persona,
        prioridad,
        tiempo,
        proyecto
    ):

        if proyecto not in self.proyectos:
            self.crear_proyecto(proyecto)

        tarea = Tarea(
            id_tarea,
            nombre,
            persona,
            prioridad,
            tiempo,
            proyecto
        )

        self.tareas[id_tarea] = tarea

        self.proyectos[proyecto].agregar_tarea(tarea)

    def agregar_dependencia(self, tarea_id, dep_id):

        if tarea_id in self.tareas and dep_id in self.tareas:

            tarea = self.tareas[tarea_id]
            dependencia = self.tareas[dep_id]

            tarea.agregar_dependencia(dependencia)

    def iniciar_tarea(self, tarea_id):

        if tarea_id not in self.tareas:
            print("ERROR: tarea inexistente")
            return

        tarea = self.tareas[tarea_id]

        if tarea.iniciar():
            print(f"TAREA {tarea_id} INICIADA")

        else:
            print(f"TAREA {tarea_id} BLOQUEADA")

    def completar_tarea(self, tarea_id):

        if tarea_id in self.tareas:

            self.tareas[tarea_id].completar()

            print(f"TAREA {tarea_id} COMPLETADA")

    def tareas_persona(self, persona):

        print(f"TAREAS DE {persona}")

        for tarea in self.tareas.values():

            if tarea.persona == persona:
                print(tarea)

    def reporte_proyecto(self, nombre):

        if nombre not in self.proyectos:
            print("Proyecto no encontrado")
            return

        proyecto = self.proyectos[nombre]

        print("==============")
        print(f"PROYECTO {nombre}")
        print(f"PROGRESO: {proyecto.progreso():.2f}%")
        print("==============")

        for tarea in proyecto.tareas:
            print(tarea)

    def mostrar_tareas(self):

        print("===== TAREAS =====")

        for tarea in self.tareas.values():
            print(tarea)


def procesar_entrada():

    sistema = TaskFlow()

    for linea in stdin:

        linea = linea.strip()

        if linea == "":
            continue

        partes = linea.split(";")

        comando = partes[0]

        if comando == "PROYECTO":

            sistema.crear_proyecto(partes[1])

        elif comando == "TAREA":

            sistema.crear_tarea(
                partes[1],
                partes[2],
                partes[3],
                Prioridad(partes[4]),
                int(partes[5]),
                partes[6]
            )

        elif comando == "DEPENDENCIA":

            sistema.agregar_dependencia(
                partes[1],
                partes[2]
            )

        elif comando == "INICIAR":

            sistema.iniciar_tarea(partes[1])

        elif comando == "COMPLETAR":

            sistema.completar_tarea(partes[1])

        elif comando == "PERSONA":

            sistema.tareas_persona(partes[1])

        elif comando == "REPORTE":

            sistema.reporte_proyecto(partes[1])

        elif comando == "MOSTRAR":

            sistema.mostrar_tareas()


procesar_entrada()
                
