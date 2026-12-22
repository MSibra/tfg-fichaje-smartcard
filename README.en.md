# Smart card time and attendance

**Manuel Sieira Bravo** · Bachelor's final project · Industrial Electronics and Automation Engineering · Universidade de Vigo

[Español](README.md) · [Academic source](tfg/) · [Design notes in Spanish](docs/diseno.md)

A worker clocks in at 08:00, leaves at 13:15 and returns at 14:00. How can one card reader record all three events without asking the worker to choose a direction?

I developed the desktop interface, the entry and exit logic, and the Python–MySQL integration. The application opens a new record on entry and completes the open record on exit. The original project also covered work areas, shifts and work orders.

## Try the offline demo

Use Python 3.10 or later from the repository root. The demo and tests only require the standard library. The database lives in memory and all identifiers are fictional.

```bash
python demo.py
python demo.py --noche
python -m unittest discover -s tests -v
```

The first example shows a worker returning after a break. In the overnight example, two people arrive on June 2. At 06:00 on June 3, the first person leaves while the second remains on site. Add `--paso` to advance one reading at a time. The terminal output is in Spanish.

## Code review

- [Read the card](tfg/conectores.py#L245-L275) via PySCard and [check for an open record](tfg/conectores.py#L343-L348).
- [Choose entry or exit](tfg/fabrica.py#L121-L133), [write the event](tfg/fabrica.py#L64-L106) and [update the Tkinter monitor](tfg/ventanapcpal.py#L174-L179).
- [Two tests](tests/test_tfg.py) exercise the original decision method with test doubles. [Six further tests](tests/test_demo.py) cover the standalone SQLite simulation.

The academic code looks for an open record across all dates but then retrieves the most recent record for the current day. These can differ after midnight. The later [demo](demo.py) stores full timestamps and closes the open record by ID. A partial unique index prevents multiple open records per person.

## Scope and provenance

The nine academic modules retain the original project structure, with connection details removed. The MySQL dump and PHP files were unavailable. The full desktop application and physical reader have not been retested here. The prototype uses the card's ATR for experiments. Different cards may share an ATR, so it cannot establish a person's identity.

The offline demo, tests and documentation were prepared after graduation with AI assistance. The commit history records this portfolio edition.
