import os
import sqlite3
from decoradores import registrar_log

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RUTA_BD = os.path.join(BASE_DIR, "registro_glucosa.db")


class registroGlucosa:
    """
    Representa un registro de glucosa almacenado en la base de datos.
    """

    def __init__(
            self,
            conexion,
            id,
            horaMed,
            nivelGlucosa,
            tipoInsulina,
            cantidadInsulina,
            fecha):
        """
        Inicializa un objeto de tipo registroGlucosa.
        """

        self.conexion = conexion
        self.id = id
        self.horaMed = horaMed
        self.nivelGlucosa = nivelGlucosa
        self.tipoInsulina = tipoInsulina
        self.cantidadInsulina = cantidadInsulina
        self.fecha = fecha
    @registrar_log
    def insertarRegistro(self):
        """
        Inserta un nuevo registro en la base de datos.
        """

        
        cursor = self.conexion.cursor()

        sql = "INSERT INTO valoresInsulina(horaMed, nivelGlucosa, tipoInsulina, cantidadInsulina, fecha) VALUES(?,?,?,?,?)"

        cursor.execute(sql, (
                self.horaMed,
                self.nivelGlucosa,
                self.tipoInsulina,
                self.cantidadInsulina,
                self.fecha
            ))

        self.conexion.commit()

        
        
    @registrar_log
    def modificarRegistro(self):
        """
        Modifica un registro existente de la base de datos.
        """

        
        cursor = self.conexion.cursor()

        sql = "UPDATE valoresInsulina SET horaMed=?, nivelGlucosa=?, tipoInsulina=?, cantidadInsulina=?, fecha=? WHERE id=?"

        cursor.execute(sql, (
                self.horaMed,
                self.nivelGlucosa,
                self.tipoInsulina,
                self.cantidadInsulina,
                self.fecha,
                self.id
            ))

        self.conexion.commit()

        
   
    def buscoDuplicado(self):
        """
        Verifica si ya existe un registro con la misma fecha y hora.
        """

        cursor = self.conexion.cursor()

        if self.id is not None:
            cursor.execute(
                "SELECT * FROM valoresInsulina WHERE horaMed=? AND fecha=? AND id!=?",
                (self.horaMed, self.fecha, self.id)
            )
        else:
            cursor.execute(
                "SELECT * FROM valoresInsulina WHERE horaMed=? AND fecha=?",
                (self.horaMed, self.fecha)
            )

        return cursor.fetchone()
    @registrar_log
    def eliminarRegistro(self):
        """
        Elimina un registro de la base de datos.
        """

        
        cursor = self.conexion.cursor()

        sql = "DELETE FROM valoresInsulina WHERE id=?"

        cursor.execute(sql, (self.id,))

        self.conexion.commit()

       


class baseDatos:
    """
    Gestiona la conexión y consultas de la base de datos.
    """

    def __init__(self):
        """
        Inicializa la conexión con SQLite.
        """

        
        self.conexion = sqlite3.connect(RUTA_BD)
        self.crearTabla()

     

    def crearTabla(self):
        """
        Crea la tabla principal si no existe.
        """

        
        cursor = self.conexion.cursor()

        sql = """CREATE TABLE IF NOT EXISTS valoresInsulina (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        horaMed TEXT NOT NULL,
                        nivelGlucosa REAL NOT NULL,
                        tipoInsulina TEXT NOT NULL,
                        cantidadInsulina REAL NOT NULL,
                        fecha TEXT NOT NULL
                    )"""

        cursor.execute(sql)
        self.conexion.commit()

      

    def mostrarTodoSQL(self):
        """
        Devuelve todos los registros almacenados.
        """

        cursor = self.conexion.cursor()
        cursor.execute(
            "SELECT * FROM valoresInsulina ORDER BY fecha DESC, horaMed DESC")
        return cursor.fetchall()

    def mostrarPorFecha(self, fecha):
        """
        Devuelve los registros correspondientes a una fecha.
        """

        cursor = self.conexion.cursor()
        cursor.execute(
            "SELECT * FROM valoresInsulina WHERE fecha=? ORDER BY horaMed DESC",
            (fecha,)
        )
        return cursor.fetchall()

    def mostrarUltimosingresos(self):
        """
        Devuelve los últimos diez registros almacenados.
        """

        cursor = self.conexion.cursor()
        cursor.execute(
            "SELECT * FROM valoresInsulina ORDER BY ID DESC, horaMed DESC LIMIT 10"
        )
        return cursor.fetchall()
