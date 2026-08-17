# Reglas Dodgem

## Restricciones del juego
Tablero de tamaño n x n, con n par y n >= 4
Cada jugador comienza con n-1 fichas.

## Configuracion inicial
A ubica n-1 fichas en la columna 1, ocupando las filas 1 hasta n-1.
B ubica n-1 fichas en la fila n, ocupando las columnas 2 hasta n.
La casilla (n,1) queda vacía

## Movimiento

### Direccion de A
El avance de A es hacia la derecha. Una ficha A puede moverse una casilla a la derecha, o lateralmente una casilla hacia arriba o abajo. NUNCA puede moverse hacia la izquierda.

### Direccion de B
El avance de B es hacia arriba. Una ficha B puede moverse una cassilla hacia arriba, o lateralmente una casilla hacia la izquierda o derecha. NUNCA puede moverse hacia abajo.

### Destino dentro del tablero
La casilla de destino debe encontrarse vacía. No existen capturas y una ficha no puede saltar sobre otra.

## Salida de fichas

### Salida de A
Una ficha A situada en la columna n puede salir del tablero mediante un movimiento hacia la derecha. Una vez fuera del tablero, se retira definitivamente de la partida. No puede salir por los bordes superior o inferior

### Salida de B
Una ficha A situada en la columna n puede salir del tablero mediante un movimiento hacia arriba. Una vez fuera del tablero, se retira definitivamente de la partida. No puede salir por los bordes izquierdo o derecho

## Victoria por salida

Un jugador gana inmediatamente cuando consigue sacar del tablero todas sus fichas. 

## Bloqueo
Si al comenzar su turno un jugador todavía tiene fichas en el tablero, pero no posee ningún movimiento legal, pierde. No se permite pasar

## Empate
Si la misma configuración del tablero con el mismo jugador en turno aparece por tercera vez, la partida termina en empate. Las condiciones de victoria o derrota anteriores tienen prioridad si se cumplen antes.


