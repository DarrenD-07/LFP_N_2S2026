# Torneo de Sudoku - Numerix Academy

Sistema de consola en Python para cargar, procesar y validar soluciones de Sudoku leídas desde archivos de formato `.lfp`, generando reportes finales en HTML.

---

## Requisitos Previos

* **Python 3.x** instalado en el sistema.
* Un entorno de terminal (PowerShell, CMD, Bash).

---

## Instrucciones de Ejecución

1. **Clonar el repositorio** (o descargar el proyecto):
   ```bash
   git clone [https://github.com/tu-usuario/tu-repositorio.git](https://github.com/tu-usuario/tu-repositorio.git)
   cd tu-repositorio

2. Ejecutar el programa
    python main.py

3. Flujo de uso en el Menú
    Para que el programa funcione correctamente, sigue este orden en el menú interactivo:

    Opciones 1, 2 y 3: Carga los archivos .lfp indicando su nombre o ruta (ej. sudokus.lfp).

    Opción 4: Ejecuta la validación y calificación de todos los intentos cargados en memoria.

    Opciones 5, 6 y 7: Genera los reportes automáticos en formato .html (reporte_resumen_sudoku.html, reporte_rendimiento_jugador.html, reporte_top10_tiempos.html).

    Opción 8: Salir de la aplicación.

4. Estructura del Proyecto
    main.py          # Menú principal e interacción en consola
    procesador.py    # Lectura de archivos .lfp y validación de matrices 9x9
    modelos.py       # Clases de POO (Sudoku, Jugador, Intento)
    reportes.py      # Generador de archivos HTML simples