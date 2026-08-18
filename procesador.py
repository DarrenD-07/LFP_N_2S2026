# procesador.py
from modelos import Sudoku, Jugador, Intento

def cargar_sudokus(ruta):
    lista = []
    with open(ruta, 'r', encoding='utf-8') as f:
        for linea in f:
            linea = linea.strip()
            if linea:
                partes = linea.split(',')
                if len(partes) >= 3:
                    lista.append(Sudoku(partes[0], partes[1], partes[2]))
    return lista


def cargar_jugadores(ruta):
    lista = []
    with open(ruta, 'r', encoding='utf-8') as f:
        for linea in f:
            linea = linea.strip()
            if linea:
                partes = linea.split(',')
                if len(partes) >= 4:
                    lista.append(Jugador(partes[0], partes[1], partes[2], partes[3]))
    return lista


def cargar_intentos(ruta):
    lista = []
    with open(ruta, 'r', encoding='utf-8') as f:
        for linea in f:
            linea = linea.strip()
            if linea:
                partes = linea.split(',')
                if len(partes) >= 5:
                    lista.append(Intento(partes[0], partes[1], partes[2], partes[3], partes[4]))
    return lista


def evaluar_intento(intento, sudoku):
    matriz_orig = sudoku.matriz
    matriz_sol = intento.matriz_solucion

    # 1. Verificar pistas fijas (diferentes de 0)
    for r in range(9):
        for c in range(9):
            pista = matriz_orig[r][c]
            if pista != 0:
                if matriz_sol[r][c] != pista:
                    intento.porcentaje_validez = 0.0
                    intento.es_correcto = False
                    return

    estructuras_validas = 0

    # 2. Validar 9 Filas
    for r in range(9):
        if set(matriz_sol[r]) == set(range(1, 10)):
            estructuras_validas += 1

    # 3. Validar 9 Columnas
    for c in range(9):
        columna = [matriz_sol[r][c] for r in range(9)]
        if set(columna) == set(range(1, 10)):
            estructuras_validas += 1

    # 4. Validar 9 Cajas 3x3
    for box in range(9):
        caja = []
        r_inicio = (box // 3) * 3
        c_inicio = (box % 3) * 3
        for r in range(r_inicio, r_inicio + 3):
            for c in range(c_inicio, c_inicio + 3):
                caja.append(matriz_sol[r][c])
        if set(caja) == set(range(1, 10)):
            estructuras_validas += 1

    # 5. Cálculo de Métricas
    intento.porcentaje_validez = round((estructuras_validas / 27.0) * 100, 2)
    intento.es_correcto = (estructuras_validas == 27)