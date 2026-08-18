def _plantilla_html(titulo, contenido_tabla):
    return f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{titulo}</title>
</head>
<body>
    <h1>{titulo}</h1>
    {contenido_tabla}
</body>
</html>"""


def generar_reporte_sudoku(sudokus_db, lista_intentos):
    filas = ""
    for s_id, s_obj in sudokus_db.items():
        intentos = [i for i in lista_intentos if i.id_sudoku == s_id]
        total = len(intentos)
        if total > 0:
            tiempo_prom = round(sum(i.tiempo_segundos for i in intentos) / total, 2)
            correctos = sum(1 for i in intentos if i.es_correcto)
            tasa_exito = round((correctos / total) * 100, 2)
        else:
            tiempo_prom = 0.0
            tasa_exito = 0.0

        filas += f"""
        <tr>
            <td align="center">{s_id}</td>
            <td align="center">{s_obj.dificultad}</td>
            <td align="center">{total}</td>
            <td align="center">{tiempo_prom} s</td>
            <td align="center">{tasa_exito}%</td>
        </tr>"""

    tabla = f"""
    <table border="1">
        <thead>
            <tr>
                <th>ID Sudoku</th>
                <th>Dificultad</th>
                <th>Intentos Recibidos</th>
                <th>Tiempo Promedio</th>
                <th>Tasa de Éxito</th>
            </tr>
        </thead>
        <tbody>{filas}</tbody>
    </table>"""
    
    with open("reporte_resumen_sudoku.html", "w", encoding="utf-8") as f:
        f.write(_plantilla_html("Reporte 1: Resumen por Sudoku", tabla))


def generar_reporte_jugador(jugadores_db, lista_intentos):
    filas = ""
    for carnet, j_obj in jugadores_db.items():
        intentos = [i for i in lista_intentos if i.carnet == carnet]
        total = len(intentos)
        if total > 0:
            validez_prom = round(sum(i.porcentaje_validez for i in intentos) / total, 2)
            tiempo_prom = round(sum(i.tiempo_segundos for i in intentos) / total, 2)
            perfectos = sum(1 for i in intentos if i.es_correcto)
        else:
            validez_prom = 0.0
            tiempo_prom = 0.0
            perfectos = 0

        filas += f"""
        <tr>
            <td align="center">{j_obj.nombre_completo}</td>
            <td align="center">{carnet}</td>
            <td align="center">{j_obj.nivel}</td>
            <td align="center">{total}</td>
            <td align="center">{validez_prom}%</td>
            <td align="center">{tiempo_prom} s</td>
            <td align="center">{perfectos}</td>
        </tr>"""

    tabla = f"""
    <table border="1">
        <thead>
            <tr>
                <th>Nombre Completo</th>
                <th>Carnet</th>
                <th>Nivel</th>
                <th>Tableros Intentados</th>
                <th>Validez Promedio</th>
                <th>Tiempo Promedio</th>
                <th>Resueltos Perfectos</th>
            </tr>
        </thead>
        <tbody>{filas}</tbody>
    </table>"""

    with open("reporte_rendimiento_jugador.html", "w", encoding="utf-8") as f:
        f.write(_plantilla_html("Reporte 2: Rendimiento por Jugador", tabla))


def generar_reporte_top10(jugadores_db, sudokus_db, lista_intentos):
    correctos = [i for i in lista_intentos if i.es_correcto]
    correctos.sort(key=lambda x: x.tiempo_segundos)
    top10 = correctos[:10]

    filas = ""
    for idx, i in enumerate(top10, 1):
        j_obj = jugadores_db.get(i.carnet)
        s_obj = sudokus_db.get(i.id_sudoku)
        nombre = j_obj.nombre_completo if j_obj else f"Carnet: {i.carnet}"
        dificultad = s_obj.dificultad if s_obj else "N/A"

        filas += f"""
        <tr>
            <td align="center">{idx}</td>
            <td align="center">{i.carnet}</td>
            <td align="center">{nombre}</td>
            <td align="center">{i.id_sudoku}</td>
            <td align="center">{dificultad}</td>
            <td align="center">{i.tiempo_segundos} s</td>
        </tr>"""

    tabla = f"""
    <table border="1">
        <thead>
            <tr>
                <th>Posición</th>
                <th>Carnet</th>
                <th>Nombre Completo</th>
                <th>ID Sudoku</th>
                <th>Dificultad</th>
                <th>Tiempo</th>
            </tr>
        </thead>
        <tbody>{filas}</tbody>
    </table>"""

    with open("reporte_top10_tiempos.html", "w", encoding="utf-8") as f:
        f.write(_plantilla_html("Reporte 3: Top 10 Mejores Tiempos", tabla))