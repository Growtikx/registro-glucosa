from datetime import *
import re
import Modelo


"""
Módulo encargado de la lógica de negocio y validaciones.
"""


CAMPOS_VACIOS = 0
DUPLICADO = 1
GLUCOSA_INVALIDA = 2
INSULINA_INVALIDA = 3
HORA_INVALIDA = 4
FECHA_INVALIDA = 5
INSERTADO = 6
MODIFICADO = 7
SIN_SELECCION = 8
ELIMINADO = 9
ERROR_BD = 99


def advertenciaGlucosa(valor):
    """
    Evalúa si el nivel de glucosa es peligroso.
    """
    nivel = int(valor)

    if nivel < 70:
        return "Nivel de glucosa MUY BAJO (hipoglucemia). Consulte a su médico."
    elif nivel > 300:
        return "Nivel de glucosa MUY ALTO (hiperglucemia). Consulte a su médico."
    else:
        return None


def esFechavalida(fecha):
    """
    Verifica que la fecha ingresada no sea futura.
    """

    fecha_obj = datetime.strptime(fecha, "%d/%m/%Y").date()

    if fecha_obj > date.today():
        return False

    return True


def validoHora(hora):
    """
    Valida el formato HH:MM.
    """

    patron = r"^([01]\d|2[0-3]):[0-5]\d$"

    return bool(re.match(patron, hora))


def validarGlucosa(valor):
    """
    Valida el valor de glucosa.
    """

    patron = r"^\d{2,3}$"

    return bool(re.match(patron, valor) and 0 <= int(valor) <= 500)


def validarInsulina(valor):
    """
    Valida la cantidad de insulina.
    """

    patron = r"^\d{1,2}$"

    return bool(
        (re.match(patron, valor) and 0 <= int(valor) <= 100)
        or valor == "00"
    )


def validoCampo(horaMed, nivelGlucosa, tipoInsulina,
                cantidadInsulina, fecha):
    """
    Verifica que todos los campos estén completos.
    """

    return all([
        horaMed.strip(),
        nivelGlucosa.strip(),
        tipoInsulina.strip(),
        cantidadInsulina.strip(),
        fecha.strip()
    ])


def selectorModo(bd, horaMed, nivelGlucosa, tipoInsulina,
                 cantidadInsulina, fecha, opcion, id):
    """
    Decide si debe insertarse o modificarse un registro.
    """

    if opcion == "modificar":

        error = validoModificacion(
            bd,
            horaMed,
            nivelGlucosa,
            tipoInsulina,
            cantidadInsulina,
            fecha,
            id
        )

        if error != MODIFICADO:
            return error

        try:

            Modelo.registroGlucosa(
                bd.conexion,
                id,
                horaMed,
                nivelGlucosa,
                tipoInsulina,
                cantidadInsulina,
                fecha
            ).modificarRegistro()

            return MODIFICADO

        except Exception:
            return ERROR_BD

    if opcion == "insertar":

        error = validoInsercion(
            bd,
            horaMed,
            nivelGlucosa,
            tipoInsulina,
            cantidadInsulina,
            fecha
        )

        if error != INSERTADO:
            return error

        try:

            Modelo.registroGlucosa(
                bd.conexion,
                None,
                horaMed,
                nivelGlucosa,
                tipoInsulina,
                cantidadInsulina,
                fecha
            ).insertarRegistro()

            return INSERTADO

        except Exception:
            return ERROR_BD


def validoModificacion(bd, horaMed, nivelGlucosa,
                       tipoInsulina, cantidadInsulina,
                       fecha, id):
    """
    Valida la modificación de un registro.
    """

    if id == "":
        return SIN_SELECCION

    if Modelo.registroGlucosa(
        bd.conexion,
        id,
        horaMed,
        nivelGlucosa,
        tipoInsulina,
        cantidadInsulina,
        fecha
    ).buscoDuplicado() is not None:

        return DUPLICADO

    return MODIFICADO


def validoInsercion(bd, horaMed, nivelGlucosa,
                    tipoInsulina, cantidadInsulina,
                    fecha):
    """
    Valida la inserción de un registro.
    """

    if Modelo.registroGlucosa(
        bd.conexion,
        None,
        horaMed,
        nivelGlucosa,
        tipoInsulina,
        cantidadInsulina,
        fecha
    ).buscoDuplicado() is not None:

        return DUPLICADO

    return INSERTADO


def llamoEliminacion(bd, id):
    """
    Elimina un registro seleccionado.
    """

    try:

        Modelo.registroGlucosa(
            bd.conexion,
            id,
            None,
            None,
            None,
            None,
            None
        ).eliminarRegistro()

        return ELIMINADO

    except Exception:
        return ERROR_BD


def seleccionRegistro(bd, modo, fecha):
    """
    Devuelve registros según el modo de visualización.
    """

    if modo == "todo":
        return bd.mostrarTodoSQL()

    elif modo == "fecha":
        return bd.mostrarPorFecha(fecha)

    elif modo == "ultimos":
        return bd.mostrarUltimosingresos()
