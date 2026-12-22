# Fichaje con tarjeta inteligente

**Manuel Sieira Bravo** · Trabajo de Fin de Grado · Ingeniería Electrónica Industrial y Automática · Universidade de Vigo

[English](README.en.md) · [Código del TFG](tfg/) · [Decisiones de diseño](docs/diseno.md) · [Demo local](demo.py)

Una persona entra a las 08:00, sale a las 13:15 y vuelve a las 14:00. ¿Cómo conservar la primera visita y registrar la segunda sin que tenga que elegir «entrada» o «salida» en la pantalla?

En mi TFG desarrollé la interfaz de escritorio, la lógica de entradas y salidas y la integración de Python con MySQL. La decisión depende del estado de la última estancia abierta. Cada entrada crea un registro y cada salida completa el correspondiente. El prototipo también contempla zonas, turnos y órdenes de trabajo.

| | Proyecto académico | Demostración posterior |
|---|---|---|
| Entrada | Lector SmartCard USB | Identificadores ficticios |
| Software | Python, Tkinter, PySCard y MySQL | Python y SQLite en memoria |
| Alcance | Nueve módulos para revisión | Fichajes reproducibles desde la terminal |
| Punto de partida | [Método de decisión](tfg/fabrica.py#L121-L133) | [Ejemplo ejecutable](demo.py) |

## Probarlo en un minuto

Desde la carpeta del repositorio, con Python 3.10 o posterior. La demo y las pruebas solo usan la biblioteca estándar. En Windows puedes sustituir `python` por `py -3` y en Linux o macOS por `python3`.

```bash
python demo.py
python demo.py --noche --paso
python -m unittest discover -s tests -v
```

El primer comando simula tres lecturas de una misma tarjeta. El segundo avanza con Intro y muestra qué pasa cuando dos personas entran de noche y solo una sale al día siguiente. Al terminar se descartan los registros.

| Estancia | Persona | Entrada | Salida |
|---|---|---|---|
| 1 | DEMO-01 | 02 jun · 22:00 | 03 jun · 06:00 |
| 2 | DEMO-02 | 02 jun · 22:15 | Abierta |

## Seguir una lectura en el código original

1. **Tarjeta.** [`lee()`](tfg/conectores.py#L245-L275) espera una tarjeta y obtiene el ATR a través de PySCard. El prototipo utiliza ese dato experimental para buscar una ficha.
2. **Decisión.** [`dentroencurso()`](tfg/conectores.py#L343-L348) comprueba si hay una estancia sin hora de salida. [`fabrica.act()`](tfg/fabrica.py#L121-L133) decide entre abrir y cerrar.
3. **Escritura.** [`meter()` y `sacar()`](tfg/fabrica.py#L64-L106) envían al conector la sentencia SQL y sus parámetros.
4. **Pantalla.** [`m_den()`](tfg/ventanapcpal.py#L174-L179) actualiza el identificador de estancia, las horas y el indicador de presencia.

## Qué se ha comprobado

- [Dos pruebas del TFG](tests/test_tfg.py) cargan la clase original y sustituyen las consultas y escrituras por dobles de prueba. Verifican qué acción elige ante cada estado.
- [Seis pruebas de la demo](tests/test_demo.py) cubren reentrada, cambio de día con dos personas, identificación desconocida, lecturas duplicadas, orden temporal e integridad de la tabla.

**Límites de la entrega.** La carpeta `tfg/` conserva los módulos académicos con los datos de conexión omitidos. Faltan el volcado de MySQL y los ficheros PHP. La aplicación completa con lector y pantalla no está validada en este paquete. El ATR puede coincidir entre tarjetas y no acredita la identidad del portador. Este prototipo sirve para estudiar el registro de presencia.

La simulación, las pruebas y la documentación de esta edición se prepararon después del TFG con ayuda de IA. Los commits corresponden a la preparación del portafolio. [Ver diferencias con el proyecto académico](docs/diseno.md).
