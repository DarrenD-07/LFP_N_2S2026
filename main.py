import os
from procesador import cargar_sudokus, cargar_jugadores, cargar_intentos, evaluar_intento
from reportes import generar_reporte_sudoku, generar_reporte_jugador, generar_reporte_top10

sudokus_db = {}
jugadores_db = {}
lista_intentos = []


def opcion_cargar_sudokus():
    global sudokus_db
    ruta = input("\nIngrese la ruta del archivo de sudokus (.lfp): ").strip()
    try:
        lista = cargar_sudokus(ruta)
        sudokus_db = {s.id_sudoku: s for s in lista}
        print(f"Se cargaron {len(sudokus_db)} sudokus correctamente.")
    except Exception as e:
        print(f"Error al cargar sudokus: {e}")


def opcion_cargar_jugadores():
    global jugadores_db
    ruta = input("\nIngrese la ruta del archivo de jugadores (.lfp): ").strip()
    try:
        lista = cargar_jugadores(ruta)
        jugadores_db = {j.carnet: j for j in lista}
        print(f"Se cargaron {len(jugadores_db)} jugadores correctamente.")
    except Exception as e:
        print(f"Error al cargar jugadores: {e}")


def opcion_cargar_intentos():
    global lista_intentos
    ruta = input("\nIngrese la ruta del archivo de intentos (.lfp): ").strip()
    try:
        lista_intentos = cargar_intentos(ruta)
        print(f"Se cargaron {len(lista_intentos)} intentos correctamente.")
    except Exception as e:
        print(f"Error al cargar intentos: {e}")


def opcion_validar_intentos():
    if not lista_intentos or not sudokus_db:
        print("Debe cargar los archivos de sudokus e intentos antes de evaluar.")
        return

    evaluados = 0
    for intento in lista_intentos:
        sudoku = sudokus_db.get(intento.id_sudoku)
        if sudoku:
            evaluar_intento(intento, sudoku)
            evaluados += 1

    print(f"Evaluación completada. Se procesaron {evaluados} intentos.")


def main():
    while True:
        print("\nTORNEO DE SUDOKU - NUMERIX ACADEMY")
        print("1. Cargar archivo de sudokus")
        print("2. Cargar archivo de jugadores")
        print("3. Cargar archivo de intentos")
        print("4. Validar y calificar intentos")
        print("5. Generar Reporte: Resumen por Sudoku")
        print("6. Generar Reporte: Rendimiento por Jugador")
        print("7. Generar Reporte: Top 10 Mejores Tiempos")
        print("8. Salir")

        opc = input("Seleccione una opción: ").strip()

        if opc == '1':
            opcion_cargar_sudokus()
        elif opc == '2':
            opcion_cargar_jugadores()
        elif opc == '3':
            opcion_cargar_intentos()
        elif opc == '4':
            opcion_validar_intentos()
        elif opc == '5':
            generar_reporte_sudoku(sudokus_db, lista_intentos)
            print("Reporte 'reporte_resumen_sudoku.html' generado exitosamente.")
        elif opc == '6':
            generar_reporte_jugador(jugadores_db, lista_intentos)
            print("Reporte 'reporte_rendimiento_jugador.html' generado exitosamente.")
        elif opc == '7':
            generar_reporte_top10(jugadores_db, sudokus_db, lista_intentos)
            print("Reporte 'reporte_top10_tiempos.html' generado exitosamente.")
        elif opc == '8':
            print("\nSaliendo del Programa")
            break
        else:
            print("Opción inválida. Por favor, seleccione una opción válida.")

if __name__ == "__main__":
    main()