"""
Shortest Path in Grid - Programación Dinámica
==============================================
Problema: Dada una matriz m*n, encontrar el costo mínimo desde (0,0) hasta
(m-1, n-1), moviéndose solo hacia la derecha, en diagonal o hacia abajo.

Relación de recurrencia:
    dp[j] = grid[i][j] + min(dp[j],       <- viene de arriba
                              dp[j-1],     <- viene de la izquierda
                              prev_diag)   <- viene de la diagonal superior izquierda

Complejidad temporal: O(m * n)
Complejidad espacial: O(n)  <- solo se mantiene una fila a la vez

Herramienta IA utilizada: Kiro (Amazon Kiro IDE)
"""


def shortest_path_grid(grid: list[list[int]]) -> int:
    """
    Calcula el costo mínimo para ir de (0,0) a (m-1, n-1).

    Movimientos permitidos:
        - Derecha:   (i, j) -> (i,   j+1)
        - Abajo:     (i, j) -> (i+1, j  )
        - Diagonal:  (i, j) -> (i+1, j+1)

    Optimización de espacio O(n):
        En lugar de guardar toda la tabla dp[m][n], solo se mantiene
        una fila dp[] de tamaño n que se actualiza fila por fila.
        La variable `prev_diag` guarda el valor dp[i-1][j-1] antes
        de que sea sobreescrito, para simular el movimiento diagonal.

    Args:
        grid: Matriz m x n de costos enteros no negativos.

    Returns:
        Costo mínimo del camino de (0,0) a (m-1, n-1).
    """
    if not grid or not grid[0]:
        return 0

    m = len(grid)
    n = len(grid[0])

    # Inicializar dp con la primera fila (solo se puede llegar moviéndose a la derecha)
    dp = [0] * n
    dp[0] = grid[0][0]
    for j in range(1, n):
        dp[j] = dp[j - 1] + grid[0][j]

    # Procesar fila por fila
    for i in range(1, m):
        new_dp = [0] * n

        # Primera columna: solo se puede llegar desde arriba
        new_dp[0] = dp[0] + grid[i][0]

        for j in range(1, n):
            # Tres opciones:
            #   dp[j]       = costo viniendo de arriba       (i-1, j)
            #   new_dp[j-1] = costo viniendo de la izquierda (i,   j-1)
            #   dp[j-1]     = costo viniendo de la diagonal  (i-1, j-1)
            best_prev = min(dp[j], new_dp[j - 1], dp[j - 1])
            new_dp[j] = grid[i][j] + best_prev

        dp = new_dp

    return dp[n - 1]


def print_full_table(grid: list[list[int]]) -> None:
    """
    Imprime la tabla DP completa (m x n) para visualizar la prueba de escritorio.
    Útil para entender la construcción paso a paso.
    """
    m = len(grid)
    n = len(grid[0])

    dp = [[0] * n for _ in range(m)]

    # Caso base: celda inicial
    dp[0][0] = grid[0][0]

    # Primera fila: solo movimiento a la derecha
    for j in range(1, n):
        dp[0][j] = dp[0][j - 1] + grid[0][j]

    # Primera columna: solo movimiento hacia abajo
    for i in range(1, m):
        dp[i][0] = dp[i - 1][0] + grid[i][0]

    # Resto de la tabla
    for i in range(1, m):
        for j in range(1, n):
            best_prev = min(dp[i - 1][j],   # arriba
                            dp[i][j - 1],   # izquierda
                            dp[i - 1][j - 1])  # diagonal
            dp[i][j] = grid[i][j] + best_prev

    print("Tabla DP completa:")
    print("  Grid original:")
    for row in grid:
        print("   ", row)
    print()
    print("  Tabla dp[i][j] = costo mínimo para llegar a (i,j):")
    for i, row in enumerate(dp):
        print(f"   fila {i}: {row}")
    print()
    print(f"  Costo mínimo (0,0) -> ({m-1},{n-1}): {dp[m-1][n-1]}")


# ─────────────────────────────────────────────
#  PRUEBA DE ESCRITORIO
# ─────────────────────────────────────────────
if __name__ == "__main__":
    # Ejemplo 1: matriz 3x3
    grid1 = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1],
    ]
    print("=" * 50)
    print("EJEMPLO 1 — Matriz 3x3")
    print("=" * 50)
    print_full_table(grid1)
    resultado1 = shortest_path_grid(grid1)
    print(f"  Resultado con O(n) espacio: {resultado1}")
    # Camino óptimo: (0,0)->diag->(1,1)->diag->(2,2) = 1+5+1 = 7
    # Pero (0,0)->der->(0,1)->diag->(1,2)->abajo->(2,2) = 1+3+1+1 = 6
    # Camino diagonal directo: 1->5->1 = 7
    # Camino: (0,0)->abajo->(1,0)->abajo->(2,0)->der->(2,1)->der->(2,2) = 1+1+4+2+1 = 9
    # Camino óptimo real: 1->3->1->1 = 6  ✓
    print()

    # Ejemplo 2: matriz 4x4
    grid2 = [
        [2, 1, 3, 2],
        [3, 4, 2, 1],
        [1, 2, 1, 3],
        [4, 3, 2, 1],
    ]
    print("=" * 50)
    print("EJEMPLO 2 — Matriz 4x4")
    print("=" * 50)
    print_full_table(grid2)
    resultado2 = shortest_path_grid(grid2)
    print(f"  Resultado con O(n) espacio: {resultado2}")
    print()

    # Ejemplo 3: matriz 1x1 (caso borde)
    grid3 = [[7]]
    print("=" * 50)
    print("EJEMPLO 3 — Matriz 1x1 (caso borde)")
    print("=" * 50)
    resultado3 = shortest_path_grid(grid3)
    print(f"  Resultado: {resultado3}  (esperado: 7)")
