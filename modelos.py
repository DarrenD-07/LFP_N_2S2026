class Sudoku:
    def __init__(self, id_sudoku, dificultad, cadena_tablero):
        self.id_sudoku = int(id_sudoku)
        self.dificultad = dificultad.strip()
        self.cadena_tablero = cadena_tablero.strip()
        self.matriz = self._cadena_a_matriz(self.cadena_tablero)

    def _cadena_a_matriz(self, cadena):
        # Filtrar solo dígitos
        solo_digitos = "".join([c for c in cadena if c.isdigit()])
        # Asegurar exactamente 81 caracteres
        if len(solo_digitos) < 81:
            solo_digitos = solo_digitos.ljust(81, '0')
        else:
            solo_digitos = solo_digitos[:81]

        matriz = []
        for i in range(0, 81, 9):
            fila = [int(char) for char in solo_digitos[i:i+9]]
            matriz.append(fila)
        return matriz


class Jugador:
    def __init__(self, carnet, nombre, apellido, nivel):
        self.carnet = int(carnet)
        self.nombre = nombre.strip()
        self.apellido = apellido.strip()
        self.nivel = nivel.strip()

    @property
    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"


class Intento:
    def __init__(self, carnet, id_sudoku, cadena_solucion, tiempo_segundos, fecha):
        self.carnet = int(carnet)
        self.id_sudoku = int(id_sudoku)
        self.cadena_solucion = cadena_solucion.strip()
        self.matriz_solucion = self._cadena_a_matriz(self.cadena_solucion)
        self.tiempo_segundos = int(tiempo_segundos)
        self.fecha = fecha.strip()
        
        # Métricas calculadas
        self.porcentaje_validez = 0.0
        self.es_correcto = False

    def _cadena_a_matriz(self, cadena):
        solo_digitos = "".join([c for c in cadena if c.isdigit()])
        if len(solo_digitos) < 81:
            solo_digitos = solo_digitos.ljust(81, '0')
        else:
            solo_digitos = solo_digitos[:81]

        matriz = []
        for i in range(0, 81, 9):
            fila = [int(char) for char in solo_digitos[i:i+9]]
            matriz.append(fila)
        return matriz