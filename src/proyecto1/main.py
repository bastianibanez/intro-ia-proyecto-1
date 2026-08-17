from typing import List, Tuple


class Ficha:
    def __init__(self, letra: str, pos_fila: int, pos_columna: int):
        self.letra = letra
        self.pos_fila = pos_fila
        self.pos_columna = pos_columna

    def __str__(self) -> str:
        return f"({self.pos_fila}, {self.pos_columna})"


class Jugador:
    def __init__(self, letra: str):
        self.letra: str = letra.upper()
        self.fichas: List[Ficha] = []

        if self.letra not in ["A", "B"]:
            raise ValueError("Un jugador debe tener como letra A o B")

        self.posiciones_anteriores: List[List[List[str]]] = []

    def agregar_ficha(self, pos_fila: int, pos_columna: int):
        self.fichas.append(Ficha(self.letra, pos_fila, pos_columna))

    def __str__(self) -> str:
        out = f"Fichas Jugador {self.letra}:"
        for ficha in self.fichas:
            print(f"  {ficha}")
        return out


class Juego:
    def __init__(self, dimension_tablero: int, jugador_a: Jugador, jugador_b: Jugador):
        if dimension_tablero % 2 != 0:
            raise ValueError("La dimension del tablero debe ser un número par")

        if dimension_tablero < 4:
            raise ValueError("La dimension del tablero debe ser mayor o igual a 4")

        self.dimension_tablero = dimension_tablero
        self.tablero = [
            ["." for _ in range(dimension_tablero)] for _ in range(dimension_tablero)
        ]

        self.jugador_a: Jugador = jugador_a
        self.jugador_b: Jugador = jugador_b

        for i in range(dimension_tablero - 1):
            self.jugador_a.agregar_ficha(i, 0)

        for i in range(dimension_tablero - 1):
            self.jugador_b.agregar_ficha(self.dimension_tablero - 1, i + 1)

        self.update_tablero()

    def update_tablero(self):
        self.tablero = [
            ["." for _ in range(self.dimension_tablero)]
            for _ in range(self.dimension_tablero)
        ]

        for ficha in self.jugador_a.fichas:
            fil, col = ficha.pos_fila, ficha.pos_columna
            self.tablero[fil][col] = self.jugador_a.letra

        for ficha in self.jugador_b.fichas:
            fil, col = ficha.pos_fila, ficha.pos_columna
            self.tablero[fil][col] = self.jugador_b.letra

    def mover_ficha(
        self, jugador: Jugador, posicion_ficha: Tuple[int, int], movimiento: str
    ):
        movimiento = movimiento.lower()
        if movimiento not in ["arriba", "abajo", "izquierda", "derecha"]:
            raise ValueError("Direccion Invalida")

        if jugador.letra == "A" and movimiento == "izquierda":
            raise ValueError("Direccion Invalida")

        if jugador.letra == "B" and movimiento == "abajo":
            raise ValueError("Direccion Invalida")

        for ficha in jugador.fichas:
            if (ficha.pos_fila, ficha.pos_columna) == posicion_ficha:
                ficha_obj = ficha
                break
            raise ValueError("Ficha inválida")

        match movimiento:
            case "arriba":
                fil_obj, col_obj = ficha_obj.pos_fila - 1, ficha_obj.pos_columna
            case "abajo":
                fil_obj, col_obj = ficha_obj.pos_fila + 1, ficha_obj.pos_columna
            case "izquierda":
                fil_obj, col_obj = ficha_obj.pos_fila, ficha_obj.pos_columna - 1
            case "derecha":
                fil_obj, col_obj = ficha_obj.pos_fila, ficha_obj.pos_columna + 1

        if fil_obj >= self.dimension_tablero or col_obj >= self.dimension_tablero:
            raise ValueError("Destino invalido")

        print(f"{fil_obj=}, {col_obj=}")

        for ficha in jugador_a.fichas + jugador_b.fichas:
            if ficha.pos_fila == fil_obj and ficha.pos_columna == col_obj:
                raise ValueError("Movimiento Invalido")

        ficha_obj.pos_fila = fil_obj
        ficha_obj.pos_columna = col_obj

        self.update_tablero()
        [print(ficha) for ficha in jugador_a.fichas]

    def __str__(self) -> str:
        out = "  "
        for i in range(self.dimension_tablero):
            out += f"{i + 1} "
        out += "\n"

        for i in range(self.dimension_tablero):
            out += f"{i + 1} "
            for j in range(self.dimension_tablero):
                out += f"{self.tablero[i][j]} "
            out += "\n"
        return out


jugador_a = Jugador("a")
jugador_b = Jugador("b")
juego = Juego(6, jugador_a, jugador_b)

print(juego)
