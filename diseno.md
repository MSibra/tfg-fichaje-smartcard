# Cómo se decide un fichaje

[Volver a la portada](../README.md) · [English overview](../README.en.md)

## Del lector al registro

El diagrama resume el caso de uso de fábrica con una persona ya dada de alta. Representa el flujo previsto. La simulación empieza con una identidad ficticia y prescinde del lector y de la interfaz gráfica.

```mermaid
flowchart TD
    A["Lectura en el terminal"] --> B["Consultar la ficha"]
    B --> C{"¿Hay una estancia abierta?"}
    C -->|No| D["Insertar una entrada"]
    C -->|Sí| E["Completar la salida por ID"]
    D --> F["Actualizar el monitor"]
    E --> F
```

La clave es conservar una fila por estancia. Una única marca de presencia por persona permitiría saber quién está dentro, pero perdería los intervalos anteriores. El método [`act()`](../tfg/fabrica.py#L121-L133) concentra la decisión en una condición.

```python
if dentroencurso(self.empl):
    self.sacar()
else:
    self.meter()
```

### Qué ocurre al cambiar la fecha

En el TFG, [`dentroencurso()`](../tfg/conectores.py#L343-L348) busca una estancia abierta de cualquier fecha. Al registrar una salida, [`relldentro()`](../tfg/conectores.py#L412-L418) pide el último registro del día actual. Si alguien entra a las 22:00 y vuelve a fichar a las 06:00 del día siguiente, la primera consulta puede encontrar la estancia y la segunda devolver una fila vacía o ningún registro. En este último caso, acceder a `self.dentro[0]` falla.

En la [simulación posterior](../demo.py), la entrada y la salida incluyen la fecha completa. Al procesar las lecturas en orden, el último registro de cada persona basta para conocer su estado. La demo cierra la fila por su identificador, incluso al día siguiente. Una transacción protege la decisión y un índice único parcial impide dos estancias abiertas para una misma persona.

Ejecuta `python demo.py --noche`. La primera fila debe quedar cerrada el 3 de junio y la segunda seguir abierta. El [caso automatizado](../tests/test_demo.py) comprueba las dos filas.

## Qué incluye cada módulo

| Fuente | Responsabilidad |
|---|---|
| [fabrica.py](../tfg/fabrica.py) | Clases de empleado, estancia en fábrica, turno y operación. |
| [conectores.py](../tfg/conectores.py) | Lector, conexión MySQL, consultas y parámetros. |
| [ventanapcpal.py](../tfg/ventanapcpal.py) | Ventana principal, controles y eventos de Tkinter. |
| [botonera.py](../tfg/botonera.py) | Mandos de lectura y selección del modo de trabajo. |
| [monitor.py](../tfg/monitor.py) | Indicadores y campos del último movimiento. |
| [zonas.py](../tfg/zonas.py) | Selección de la zona de trabajo. |
| [adder.py](../tfg/adder.py) | Formulario de alta de empleados. |
| [registroempleados.py](../tfg/registroempleados.py) | Consulta de los registros por pestañas. |
| [pdf.py](../tfg/pdf.py) | Exportación de tablas a informes con ReportLab. |

La ventana principal contiene también definiciones de varios controles que aparecen en módulos independientes. Se conservan para mostrar cómo se organizó la interfaz. Esta selección excluye ocho variantes, copias y borradores.

## Límites y siguientes comprobaciones

- **Hardware.** El diseño inicial contempló Arduino y RFID. Las pruebas del TFG se hicieron con lector SmartCard USB y simulación en PC. En Raspberry Pi se probó software, sin montaje completo.
- **Identificación.** La lectura del ATR caracteriza la respuesta inicial de la tarjeta. Para un sistema real habría que validar la identidad y los permisos por separado.
- **Interfaz.** En [el manejador de lectura](../tfg/ventanapcpal.py#L267-L286) se consulta `f.io()` antes de que `meter()` o `sacar()` asignen el estado. Habría que corregir la inicialización y probar el flujo completo de altas y lecturas con el esquema adecuado.
- **Demo.** Usa fechas locales simuladas con precisión de un segundo. Rechaza una repetición en el mismo segundo y las lecturas fuera de orden. Una segunda lectura involuntaria en un segundo distinto aún puede provocar una salida. Una ampliación razonable sería procesar un único evento por presentación de tarjeta y ensayar la retirada y reinserción.
- **Alcance de las pruebas.** SQLite permite comprobar la regla de negocio. La integración con el lector, MySQL, la interfaz de escritorio y los informes requiere un entorno independiente.
