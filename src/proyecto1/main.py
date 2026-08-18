from typing import List, Literal, Tuple, get_args

## Qué movimientos son inválidos?
## A: Izquierda, fila < 1, fila > n
## B: Abajo, columna < 1, columna > n
## Todos: Casilla ocupada

#  TODO:
# - Agregar deteccion de empate
# - Agregar deteccion de ganador
# - Implementar loop de juego
# - Implementar seleccion de casillas por input()
# - Implementar movimiento de fichas por input()

Direccion = Literal["arriba", "abajo", "izquierda", "derecha"]
DIRECCIONES: tuple[Direccion, ...] = get_args(Direccion)


class Ficha:
    def __init__(self, letra: str, pos_fila: int, pos_columna: int):
        self.letra = letra
        self.pos_fila = pos_fila
        self.pos_columna = pos_columna

    def posicion_destino(self, direccion_movimiento: Direccion) -> Tuple[int, int]:
        match direccion_movimiento:
            case "arriba":
                return (self.pos_fila - 1, self.pos_columna)
            case "abajo":
                return (self.pos_fila + 1, self.pos_columna)
            case "izquierda":
                return (self.pos_fila, self.pos_columna - 1)
            case "derecha":
                return (self.pos_fila, self.pos_columna + 1)

    def mover_ficha(self, direccion_movimiento: Direccion) -> None:
        self.pos_fila, self.pos_columna = self.posicion_destino(direccion_movimiento)

    def __str__(self) -> str:
        return f"({self.pos_fila}, {self.pos_columna})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Ficha):
            return False

        if not self.letra == other.letra:
            return False

        if not self.pos_fila == other.pos_fila:
            return False

        if not self.pos_columna == other.pos_columna:
            return False

        return True


class Jugador:
    def __init__(self, letra: str) -> None:
        self.letra: str = letra.upper()
        self.fichas: List[Ficha] = []

        if self.letra not in ["A", "B"]:
            raise ValueError("Un jugador debe tener como letra A o B")

        self.posiciones_anteriores: List[List[List[str]]] = []

    def agregar_ficha(self, pos_fila: int, pos_columna: int) -> None:
        self.fichas.append(Ficha(self.letra, pos_fila, pos_columna))

    def tiene_ficha(self, ficha: Ficha) -> bool:
        for f in self.fichas:
            if f == ficha:
                return True
        return False

    def get_ficha(self, pos_fila, pos_columna) -> Ficha:
        ficha = Ficha(self.letra, pos_fila, pos_columna)
        for f in self.fichas:
            if f == ficha:
                return f
        raise ValueError("Ficha no existe")

    def retirar_ficha(self, ficha):
        self.fichas = [f for f in self.fichas if not f == ficha]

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
        self._reset_tablero()

        self.jugador_a: Jugador = jugador_a
        self.jugador_b: Jugador = jugador_b

        for i in range(dimension_tablero - 1):
            self.jugador_a.agregar_ficha(i, 0)

        for i in range(dimension_tablero - 1):
            self.jugador_b.agregar_ficha(self.dimension_tablero - 1, i + 1)

        self._update_tablero()

    def _reset_tablero(self):
        self.tablero = [
            ["." for _ in range(self.dimension_tablero)]
            for _ in range(self.dimension_tablero)
        ]

    def _update_tablero(self):
        self._reset_tablero()

        for ficha in self.jugador_a.fichas:
            fil, col = ficha.pos_fila, ficha.pos_columna
            self.tablero[fil][col] = self.jugador_a.letra

        for ficha in self.jugador_b.fichas:
            fil, col = ficha.pos_fila, ficha.pos_columna
            self.tablero[fil][col] = self.jugador_b.letra

    def mover_ficha(
        self,
        jugador: Jugador,
        fila_ficha: int,
        columna_ficha: int,
        direccion_movimiento: Direccion,
    ):
        fila_ficha, columna_ficha = fila_ficha - 1, columna_ficha - 1
        ficha = jugador.get_ficha(fila_ficha, columna_ficha)

        if not self._es_movimiento_valido(jugador, ficha, direccion_movimiento):
            raise ValueError("Movimiento Invalido")

        if self._debe_retirar_ficha(jugador, ficha, direccion_movimiento):
            jugador.retirar_ficha(ficha)

        ficha.mover_ficha(direccion_movimiento)
        self._update_tablero()

    def _debe_retirar_ficha(
        self, jugador: Jugador, ficha: Ficha, direccion_movimiento: Direccion
    ) -> bool:
        fila_destino, columna_destino = ficha.posicion_destino(direccion_movimiento)

        if jugador.letra == "A" and columna_destino == self.dimension_tablero:
            return True

        if jugador.letra == "B" and fila_destino == -1:
            return True
        return False

    def _es_casilla_libre(self, fila: int, columna: int):
        for ficha in self.jugador_a.fichas + self.jugador_b.fichas:
            if fila == ficha.pos_fila and columna == ficha.pos_columna:
                return False
        return True

    def _es_movimiento_valido(
        self, jugador: Jugador, ficha: Ficha, direccion_movimiento: Direccion
    ) -> bool:
        if not jugador.tiene_ficha(ficha):
            return False

        if jugador.letra == "A" and direccion_movimiento == "izquierda":
            return False

        if jugador.letra == "B" and direccion_movimiento == "abajo":
            return False

        fila_objetivo, columna_objetivo = ficha.posicion_destino(direccion_movimiento)

        if not self._es_casilla_libre(fila_objetivo, columna_objetivo):
            return False

        if jugador.letra == "A" and (
            not 0 <= fila_objetivo < self.dimension_tablero
            or not 0
            <= columna_objetivo
            <= self.dimension_tablero  # <= porque puede salir por la derecha
        ):
            return False

        if jugador.letra == "B" and (
            not -1  # -1 porque puede salir por arriba
            <= fila_objetivo
            < self.dimension_tablero
            or not 0 <= columna_objetivo < self.dimension_tablero
        ):
            return False

        return True

    def _existen_movimiento_validos(self, jugador: Jugador) -> bool:
        for ficha in jugador.fichas:
            for direccion in DIRECCIONES:
                if self._es_movimiento_valido(jugador, ficha, direccion):
                    return True
        return False

    def _es_empate(self) -> bool:
        raise NotImplementedError("Falta implementar deteccion de empates")

    def _es_fin_juego(self) -> bool:
        if len(self.jugador_a.fichas) == 0:
            return True
        if not self._existen_movimiento_validos(jugador_a):
            return True

        if len(self.jugador_b.fichas) == 0:
            return True
        if not self._existen_movimiento_validos(jugador_b):
            return True

        # if self._es_empate():
        # return True

        return False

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


if __name__ == "__main__":
    jugador_a = Jugador("a")
    jugador_b = Jugador("b")
    juego = Juego(6, jugador_a, jugador_b)

    juego.mover_ficha(jugador_a, 1, 1, "derecha")
    juego.mover_ficha(jugador_a, 1, 2, "derecha")
    juego.mover_ficha(jugador_a, 1, 3, "derecha")
    juego.mover_ficha(jugador_a, 1, 4, "derecha")
    juego.mover_ficha(jugador_a, 1, 5, "abajo")
    juego.mover_ficha(jugador_a, 2, 5, "arriba")

    juego.mover_ficha(jugador_b, 6, 5, "arriba")
    juego.mover_ficha(jugador_b, 5, 5, "arriba")
    juego.mover_ficha(jugador_b, 4, 5, "arriba")
    juego.mover_ficha(jugador_b, 3, 5, "arriba")

    print(juego)
