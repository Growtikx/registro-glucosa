import os
from tkinter import *
from tkinter import ttk
from tkinter.messagebox import *
from tkcalendar import *
from datetime import *
from decoradores import registrar_evento
import Controlador
import Modelo


class Vista:
    """
    Interfaz gráfica principal del sistema de registro de glucosa.
    """

    def __init__(self, bd):
        """
        Inicializa la ventana principal y la base de datos.
        """

        self.bd = bd

        self.root = Tk()
        self.root.title("Registro personal de glucosa")
        self.root.resizable(False, False)

        self.fechaCalendario = date.today().strftime("%d/%m/%Y")

        self.crear_widgets()

    def crear_widgets(self):
        """
        Crea todos los componentes gráficos de la interfaz.
        """

        hoy = date.today()

        BASE_DIR = os.path.dirname(os.path.abspath(__file__))

        ruta_logo = os.path.join(BASE_DIR, "logo5.png")

        logo = Canvas(self.root, width=90, height=90)
        logo.grid(row=0, column=4)

        self.logoUmbrella = PhotoImage(file=ruta_logo)

        logo.create_image(0, 0, anchor=NW, image=self.logoUmbrella)

        cabecera = Label(
            self.root,
            text="Registro para Diabéticos",
            bg="red",
            font=("Arial", 20)
        )

        cabecera.grid(
            row=0,
            column=0,
            pady=10,
            sticky="ew",
            columnspan=4
        )

        Label(
            self.root,
            text="Hora de la medición:",
            font=("Arial", 12)
        ).grid(row=1, column=0, padx=30, pady=5, sticky=EW)

        Label(
            self.root,
            text="Nivel de glucosa en mg/dL:",
            font=("Arial", 12)
        ).grid(row=2, column=0, padx=30, pady=5, sticky=EW)

        Label(
            self.root,
            text="Tipo de insulina aplicada:",
            font=("Arial", 12)
        ).grid(row=3, column=0, padx=30, pady=5, sticky=EW)

        Label(
            self.root,
            text="Cantidad de insulina aplicada:",
            font=("Arial", 12)
        ).grid(row=4, column=0, padx=30, pady=5, sticky=EW)

        self.horas = Entry(self.root, width=10)
        self.horas.grid(row=1, column=1, padx=10, pady=5, sticky=W)

        self.minutos = Entry(self.root, width=10)
        self.minutos.grid(row=1, column=1, padx=10, pady=5, sticky=E)

        Label(self.root, text=":", font=("Arial", 15)).grid(
            row=1,
            column=1
        )

        self.nivelGlucosa = Entry(self.root, width=30)

        self.nivelGlucosa.grid(
            row=2,
            column=1,
            padx=10,
            pady=5,
            sticky=W
        )

        opciones = ["Rápida", "Lenta", "Basal", "Ninguna"]

        self.comboInsulina = ttk.Combobox(
            self.root,
            values=opciones,
            state="readonly",
            width=28
        )

        self.comboInsulina.grid(
            row=3,
            column=1,
            padx=10,
            pady=5,
            sticky=W
        )

        self.cantidadInsulina = Entry(self.root, width=30)

        self.cantidadInsulina.grid(
            row=4,
            column=1,
            padx=10,
            pady=5,
            sticky=W
        )

        self.comboInsulina.bind(
            "<<ComboboxSelected>>",
            lambda event: self.campoInsulina()
        )

        self.Calendario = Calendar(
            self.root,
            selectmode="day",
            year=hoy.year,
            month=hoy.month,
            day=hoy.day,
            font=("Arial", 12),
            date_pattern="dd/mm/yyyy"
        )
       

        self.Calendario.grid(
            row=1,
            column=3,
            rowspan=4,
            padx=20,
            pady=10,
            sticky="n"
        )

        self.Calendario.bind(
            "<<CalendarSelected>>",
            lambda event: self.actualizarCalendario()
        )

        self.ventana = ttk.Treeview(
            self.root,
            columns=(
                "Hora",
                "Glucosa",
                "Tipo Insulina",
                "Cantidad Insulina",
                "Fecha"
            )
        )

        self.ventana.heading("#0", text="ID")
        self.ventana.column("#0", width=50, anchor="center")

        self.ventana.heading("Hora", text="Hora")
        self.ventana.column("Hora", width=150, anchor="center")

        self.ventana.heading("Glucosa", text="Glucosa")
        self.ventana.column("Glucosa", width=200, anchor="center")

        self.ventana.heading("Tipo Insulina", text="Tipo")
        self.ventana.column("Tipo Insulina", width=200, anchor="center")

        self.ventana.heading("Cantidad Insulina", text="Cantidad")
        self.ventana.column("Cantidad Insulina", width=250, anchor="center")

        self.ventana.heading("Fecha", text="Fecha")
        self.ventana.column("Fecha", width=150, anchor="center")

        self.ventana.grid(
            row=10,
            column=0,
            columnspan=4,
            padx=20,
            pady=10,
            sticky="ew"
        )
        
        self.ventana.bind("<<TreeviewSelect>>", lambda event: self.cargar_datos_seleccionados())
        scrollbar = ttk.Scrollbar(
            self.root,
            orient="vertical",
            command=self.ventana.yview
        )

        self.ventana.configure(yscrollcommand=scrollbar.set)

        scrollbar.grid(row=10, column=4, sticky="ns")

        frame_botones = Frame(self.root)

        frame_botones.grid(
            row=1,
            column=2,
            rowspan=4,
            padx=10,
            pady=5,
            sticky="nsew"
        )

        Button(
            frame_botones,
            text="Guardar Registro",
            font=("Arial", 12),
            bg="green",
            command=lambda: self.ejecutarBoton("insertar")
        ).grid(row=5, column=0, columnspan=3, pady=10)

        Button(
            frame_botones,
            text="Mostrar Últimos Ingresos",
            font=("Arial", 12),
            bg="yellow",
            command=lambda: self.refrescarVista("ultimos")
        ).grid(row=6, column=0, columnspan=3, pady=10)

        Button(
            frame_botones,
            text="Mostrar Todos",
            font=("Arial", 12),
            bg="cyan",
            command=lambda: self.refrescarVista("todo")
        ).grid(row=7, column=0, columnspan=3, pady=10)

        Button(
            frame_botones,
            text="Modificar Registro",
            font=("Arial", 12),
            bg="blue",
            command=lambda: self.ejecutarBoton("modificar")
        ).grid(row=8, column=0, columnspan=3, pady=10)

        Button(
            frame_botones,
            text="Eliminar Registro",
            font=("Arial", 12),
            bg="coral",
            command=self.borroRegistro
        ).grid(row=9, column=0, columnspan=3, pady=10)

        self.refrescarVista("fecha")

    def ejecutarBoton(self, opcion):
        """
        Obtiene los datos ingresados, formatea el tiempo y ejecuta la acción seleccionada.
        """
    
        hora_ingresada = self.horas.get().strip()
        minuto_ingresado = self.minutos.get().strip()

    
        if hora_ingresada.isdigit():
            hora_ingresada = hora_ingresada.zfill(2)
            
        if minuto_ingresado.isdigit():
            minuto_ingresado = minuto_ingresado.zfill(2)

    
        horaMed = hora_ingresada + ":" + minuto_ingresado

        nivelGlucosa = self.nivelGlucosa.get()

        tipoInsulina = self.comboInsulina.get()

        cantidadInsulina = self.cantidadInsulina.get()

        fecha = self.Calendario.get_date()

        idTreeview = self.focoModificar()

        self.validoRegistro(
            horaMed,
            nivelGlucosa,
            tipoInsulina,
            cantidadInsulina,
            fecha,
            opcion,
            idTreeview
        )

    def limpiarFormulario(self):
        """Limpia todos los campos del formulario."""
        self.horas.delete(0, END)
        self.minutos.delete(0, END)
        self.nivelGlucosa.delete(0, END)
        self.comboInsulina.set("Ninguna")
        self.campoInsulina()
        self.Calendario.selection_set(date.today())

    def cargar_datos_seleccionados(self):
        """
        Carga los datos del registro seleccionado en la tabla dentro de los campos del formulario,
        limpiando los decimales .0 de los campos numéricos.
        """
        seleccionado = self.ventana.focus()
        if not seleccionado:
            return
        valores = self.ventana.item(seleccionado, "values")
        hora_completa = valores[0].split(":")
        self.horas.delete(0, END)
        self.horas.insert(0, hora_completa[0])
        self.minutos.delete(0, END)
        self.minutos.insert(0, hora_completa[1])
        glucosa_limpia = valores[1].split(".")[0] if "." in valores[1] else valores[1]
        self.nivelGlucosa.delete(0, END)
        self.nivelGlucosa.insert(0, glucosa_limpia)
        self.comboInsulina.set(valores[2])
        self.campoInsulina() 
        cantidad_limpia = valores[3].split(".")[0] if "." in valores[3] else valores[3]
        self.cantidadInsulina.config(state="normal")
        self.cantidadInsulina.delete(0, END)
        self.cantidadInsulina.insert(0, cantidad_limpia)
        if valores[2] == "Ninguna":
            self.cantidadInsulina.config(state="disabled")
        fecha_obj = datetime.strptime(valores[4], "%d/%m/%Y").date()
        self.Calendario.selection_set(fecha_obj)

  
    def validoRegistro(self, horaMed, nivelGlucosa,
                       tipoInsulina, cantidadInsulina,
                       fecha, opcion, id):
        """
        Valida los datos ingresados antes de enviarlos al controlador.
        """

        if tipoInsulina == "Ninguna":
            cantidadInsulina = "00"

        if not Controlador.validoCampo(
            horaMed,
            nivelGlucosa,
            tipoInsulina,
            cantidadInsulina,
            fecha
        ):

            showerror("Error", "Complete todos los campos.")
            return

        if not Controlador.validarGlucosa(nivelGlucosa):

            showerror("Error", "Valor de glucosa inválido.")
            return

        if not Controlador.validarInsulina(cantidadInsulina):

            showerror("Error", "Valor de insulina inválido.")
            return

        if not Controlador.validoHora(horaMed):

            showerror("Error", "Hora inválida.")
            return

        if not Controlador.esFechavalida(fecha):

            showerror("Error", "Fecha inválida.")
            return

        
        advertencia = Controlador.advertenciaGlucosa(nivelGlucosa)

        if advertencia:
            registrar_evento(f"ALERTA MÉDICA - {advertencia} (Glucosa: {nivelGlucosa} mg/dL)")
            showwarning("Advertencia médica", advertencia)

        error = Controlador.selectorModo(
                self.bd,
                horaMed,
                nivelGlucosa,
                tipoInsulina,
                cantidadInsulina,
                fecha,
                opcion,
                id)

        if error == Controlador.DUPLICADO:

            showerror(
                "Error",
                "Ya existe un registro con esa fecha y hora."
            )

        elif error == Controlador.SIN_SELECCION:

            showerror(
                "Error",
                "Seleccione un registro."
            )

        elif error == Controlador.INSERTADO:

            showinfo(
                "Registro guardado",
                "Registro insertado correctamente."
            )

            self.refrescarVista("fecha")

        elif error == Controlador.MODIFICADO:

            showinfo(
                "Registro modificado",
                "Registro modificado correctamente."
            )
            self.limpiarFormulario()
            self.refrescarVista("fecha")

        elif error == Controlador.ERROR_BD:

            showerror(
                "Error",
                "Ocurrió un problema con la base de datos."
            )

    def refrescarVista(self, modo):
        """
        Actualiza la tabla de registros mostrados.
        """

        registros = Controlador.seleccionRegistro(
            self.bd,
            modo,
            self.fechaCalendario
        )

        self.actualizarVistaFecha(registros)

    def actualizarVistaFecha(self, registros):
        """
        Inserta los registros obtenidos en el Treeview.
        """

        for item in self.ventana.get_children():
            self.ventana.delete(item)

        for reg in registros:

            id_ = reg[0]

            valores = reg[1:]

            self.ventana.insert(
                "",
                "end",
                text=id_,
                values=valores
            )

    def actualizarCalendario(self):
        """
        Actualiza la fecha seleccionada del calendario.
        """

        self.fechaCalendario = self.Calendario.get_date()

        self.refrescarVista("fecha")

    def focoModificar(self):
        """
        Obtiene el ID del registro seleccionado.
        """

        seleccionado = self.ventana.focus()

        if not seleccionado:
            return ""

        return self.ventana.item(seleccionado, "text")

    def borroRegistro(self):
        """
        Elimina el registro seleccionado por el usuario.
        """

        idSeleccionado = self.focoModificar()

        if idSeleccionado == "":

            showerror(
                "Error",
                "Seleccione un registro."
            )

            return

        respuesta = askyesno(
            "Confirmar eliminación",
            "¿Desea eliminar el registro?"
        )

        if respuesta:

            error = Controlador.llamoEliminacion(
                self.bd,
                idSeleccionado
            )

            if error == Controlador.ELIMINADO:

                showinfo(
                    "Registro eliminado",
                    "Registro eliminado correctamente."
                )

                self.refrescarVista("fecha")

            else:

                showerror(
                    "Error",
                    "No se pudo eliminar el registro."
                )

    def campoInsulina(self):
        """
        Habilita o deshabilita el campo de cantidad de insulina.
        """

        if self.comboInsulina.get() == "Ninguna":

            self.cantidadInsulina.delete(0, END)

            self.cantidadInsulina.config(state="disabled")

        else:

            self.cantidadInsulina.config(state="normal")


if __name__ == "__main__":
    bd = Modelo.baseDatos()
    app = Vista(bd)
    app.root.mainloop()
