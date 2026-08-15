from functools import wraps
from observer import observable


def registrar_evento(mensaje):
    observable.notificar(mensaje)


def registrar_log(func):
    @wraps(func)
    def wrapper(*args, **kwargs):

        acciones = {
            "insertarRegistro": "INSERTAR",
            "modificarRegistro": "MODIFICAR",
            "eliminarRegistro": "ELIMINAR"
        }

        accion = acciones.get(func.__name__, func.__name__)

        observable.notificar(accion)

        return func(*args, **kwargs)

    return wrapper