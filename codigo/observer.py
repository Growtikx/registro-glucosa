import os
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RUTA_LOG = os.path.join(BASE_DIR, "registro.log")


class Observer:

    def actualizar(self, mensaje):
        pass


class LoggerObserver(Observer):

    def actualizar(self, mensaje):

        fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

        with open(RUTA_LOG, "a", encoding="utf-8") as archivo:
            archivo.write(f"[{fecha_hora}] {mensaje}\n")


class Observable:

    def __init__(self):

        self.observadores = []

    def agregar_observador(self, observador):

        self.observadores.append(observador)

    def notificar(self, mensaje):

        for observador in self.observadores:

            observador.actualizar(mensaje)


observable = Observable()

logger = LoggerObserver()

observable.agregar_observador(logger)