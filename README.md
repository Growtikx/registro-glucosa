# Registro de Glucosa

Aplicación de escritorio en Python (Tkinter) para que una persona diabética lleve el registro
diario de sus mediciones de glucosa y las dosis de insulina aplicadas. Permite cargar, modificar,
eliminar y consultar registros por fecha, con validaciones de datos y alertas médicas automáticas
para valores de glucosa fuera de rango.

Trabajo final de una diplomatura en Python — aplica patrón **MVC**, patrón **Observer** (para el
registro de eventos en un log) y un **decorador** para instrumentar automáticamente las
operaciones sobre la base de datos. Incluye documentación técnica generada con **Sphinx**.

> Desarrollado con asistencia de Claude (Anthropic).

![Captura de la aplicación](assets/captura.png)

## Funcionalidad

- Carga de mediciones: hora, nivel de glucosa (mg/dL), tipo de insulina aplicada (Rápida, Lenta,
  Basal o Ninguna) y cantidad.
- Validación de todos los campos (formato de hora, rango de glucosa, rango de insulina, fecha no
  futura) antes de guardar.
- Alerta automática cuando la glucosa registrada es muy baja (hipoglucemia) o muy alta
  (hiperglucemia).
- Bloqueo de registros duplicados (misma fecha y hora).
- Modificación y eliminación de registros existentes, seleccionándolos desde la tabla.
- Vistas: todos los registros, registros de una fecha puntual (elegida en el calendario) o los
  últimos 10 ingresos.
- Cada inserción, modificación o eliminación queda registrada con fecha y hora en un archivo de
  log (`registro.log`), a través de un patrón Observer.

## Arquitectura

- `Modelo.py` — acceso a datos: conexión SQLite, creación de la tabla y operaciones CRUD sobre
  `registroGlucosa`.
- `Vista.py` — interfaz gráfica (Tkinter + tkcalendar) y su lógica de interacción.
- `Controlador.py` — validaciones y reglas de negocio (formato de hora, rangos válidos, detección
  de duplicados, alertas médicas).
- `observer.py` — patrón Observer: un `Observable` notifica eventos a los observadores
  suscriptos (por ahora, un `LoggerObserver` que escribe en `registro.log`).
- `decoradores.py` — decorador `@registrar_log` que envuelve las operaciones de inserción,
  modificación y eliminación del modelo para notificarlas automáticamente al Observer, sin
  mezclar esa lógica con el código de acceso a datos.

## Instalación y ejecución

Requiere Python 3.10+. Tkinter viene incluido con Python en Windows y macOS; en Linux puede
requerir instalarlo aparte (por ejemplo en Ubuntu/Debian: `sudo apt install python3-tk`).

```bash
git clone https://github.com/TU_USUARIO/registro-glucosa.git
cd registro-glucosa
pip install -r requirements.txt
python codigo/Vista.py
```

La base de datos SQLite (`registro_glucosa.db`) se crea automáticamente en la carpeta `codigo/`
la primera vez que se ejecuta el programa — no está incluida en el repositorio.

## Documentación técnica

La carpeta `docs/` contiene la documentación generada con Sphinx a partir de los docstrings del
código (`docs/source`) y su versión ya compilada en HTML (`docs/build/html/index.html`), que se
puede abrir directamente en el navegador.

Para regenerarla:

```bash
cd docs
pip install sphinx furo
make html
```

## Licencia

Este proyecto está bajo licencia MIT — ver [LICENSE](LICENSE).
