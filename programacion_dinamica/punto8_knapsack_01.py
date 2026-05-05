"""
0/1 Knapsack - Programación Dinámica
=====================================
Problema: Maximizar la ganancia eligiendo productos que caben en la mochila
sin fraccionar (peso máximo = 8).

Datos del problema:
    Producto:  A   B   C   D   E
    Peso (w):  1   3   4   5   7
    Valor (v): 2   5  10  14  15

Relación de recurrencia:
    dp[i][w] = max(dp[i-1][w],                        <- no tomar item i
                   dp[i-1][w - peso[i]] + valor[i])   <- tomar item i (si w >= peso[i])

    Caso base: dp[0][w] = 0 para todo w

Complejidad temporal: O(n * W)   donde n = número de items, W = capacidad
Complejidad espacial: O(n * W)   para la tabla completa (se puede reducir a O(W))

Herramienta IA utilizada: Kiro (Amazon Kiro IDE)
"""


def knapsack_01(weights: list[int], values: list[int], capacity: int,
                names: list[str] = None) -> tuple[int, list[str]]:
    """
    Resuelve el problema de la mochila 0/1 con programación dinámica.

    Construcción de la tabla:
        - Filas: items del 0 al n (fila 0 = sin items, valor 0)
        - Columnas: capacidades del 0 al W
        - dp[i][w]: máximo valor usando los primeros i items con capacidad w

    Para cada celda dp[i][w]:
        1. Si no tomamos el item i: dp[i][w] = dp[i-1][w]
        2. Si tomamos el item i (solo si peso[i-1] <= w):
               dp[i][w] = dp[i-1][w - peso[i-1]] + valor[i-1]
        3. Tomamos el máximo de las dos opciones.

    Reconstrucción de la solución:
        Recorremos la tabla de atrás hacia adelante. Si dp[i][w] != dp[i-1][w],
        el item i fue incluido; reducimos w en peso[i-1] y continuamos.

    Args:
        weights:  Lista de pesos de cada item.
        values:   Lista de valores de cada item.
        capacity: Capacidad máxima de la mochila.
        names:    Nombres opcionales de los items para mostrar resultados.

    Returns:
        Tupla (valor_máximo, lista_de_items_seleccionados).
    """
    n = len(weights)
    if names is None:
        names = [f"Item{i+1}" for i in range(n)]

    # Construir tabla dp de tamaño (n+1) x (capacity+1)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w_i = weights[i - 1]
        v_i = values[i - 1]
        for w in range(capacity + 1):
            # Opción 1: no tomar el item i
            dp[i][w] = dp[i - 1][w]
            # Opción 2: tomar el item i (si cabe)
            if w_i <= w:
                with_item = dp[i - 1][w - w_i] + v_i
                if with_item > dp[i][w]:
                    dp[i][w] = with_item

    # Reconstruir qué items se tomaron
    selected = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(names[i - 1])
            w -= weights[i - 1]
    selected.reverse()

    return dp[n][capacity], selected, dp


def print_dp_table(dp: list[list[int]], names: list[str], capacity: int) -> None:
    """Imprime la tabla DP de forma legible."""
    n = len(names)
    header = "Item\\Cap |" + "".join(f" {c:3}" for c in range(capacity + 1))
    print(header)
    print("-" * len(header))
    print("  (none) |" + "".join(f" {dp[0][c]:3}" for c in range(capacity + 1)))
    for i in range(1, n + 1):
        print(f"  {names[i-1]:6}  |" + "".join(f" {dp[i][c]:3}" for c in range(capacity + 1)))


def greedy_knapsack(weights: list[int], values: list[int], capacity: int,
                    names: list[str], strategy: str) -> tuple[int, list[str]]:
    """
    Intento de resolver la mochila 0/1 con enfoque voraz (para comparar).

    Estrategias:
        'value'  -> ordenar por mayor valor
        'weight' -> ordenar por menor peso
        'ratio'  -> ordenar por mayor relación valor/peso

    NOTA: El enfoque voraz NO garantiza la solución óptima para 0/1 knapsack
    porque los items no se pueden fraccionar. Al tomar una decisión local
    óptima, puede bloquearse la combinación global óptima.
    """
    items = list(zip(names, weights, values))

    if strategy == 'value':
        items.sort(key=lambda x: x[2], reverse=True)
    elif strategy == 'weight':
        items.sort(key=lambda x: x[1])
    elif strategy == 'ratio':
        items.sort(key=lambda x: x[2] / x[1], reverse=True)

    total_value = 0
    total_weight = 0
    selected = []

    for name, w, v in items:
        if total_weight + w <= capacity:
            selected.append(name)
            total_weight += w
            total_value += v

    return total_value, selected


# ─────────────────────────────────────────────
#  PRUEBA DE ESCRITORIO
# ─────────────────────────────────────────────
if __name__ == "__main__":
    # Datos del problema
    names    = ["A", "B", "C", "D", "E"]
    weights  = [1,   3,   4,   5,   7]
    values   = [2,   5,  10,  14,  15]
    capacity = 8

    print("=" * 60)
    print("PROBLEMA DE LA MOCHILA 0/1 — Programación Dinámica")
    print("=" * 60)
    print(f"Capacidad máxima: {capacity}")
    print(f"{'Producto':<10} {'Peso':>6} {'Valor':>7}")
    print("-" * 26)
    for n, w, v in zip(names, weights, values):
        print(f"{n:<10} {w:>6} {v:>7}")
    print()

    # ── Solución con Programación Dinámica ──
    max_val, selected_items, dp_table = knapsack_01(weights, values, capacity, names)

    print("─" * 60)
    print("TABLA DP  (dp[item][capacidad] = máximo valor alcanzable)")
    print("─" * 60)
    print_dp_table(dp_table, names, capacity)
    print()

    print("─" * 60)
    print("RESULTADO — Programación Dinámica")
    print("─" * 60)
    sel_weight = sum(weights[names.index(n)] for n in selected_items)
    sel_value  = sum(values[names.index(n)]  for n in selected_items)
    print(f"  Items seleccionados : {selected_items}")
    print(f"  Peso total          : {sel_weight}")
    print(f"  Valor total (óptimo): {sel_value}")
    print()

    # ── Comparación con enfoques voraces ──
    print("─" * 60)
    print("COMPARACIÓN CON ENFOQUES VORACES (para demostrar su falla)")
    print("─" * 60)
    strategies = [
        ('ratio',  'Mayor relación valor/peso'),
        ('value',  'Mayor valor primero'),
        ('weight', 'Menor peso primero'),
    ]
    for strat_key, strat_name in strategies:
        g_val, g_items = greedy_knapsack(weights, values, capacity, names, strat_key)
        g_weight = sum(weights[names.index(n)] for n in g_items)
        optimo = "✓ ÓPTIMO" if g_val == max_val else "✗ SUBÓPTIMO"
        print(f"\n  Estrategia: {strat_name}")
        print(f"    Items    : {g_items}")
        print(f"    Peso     : {g_weight}")
        print(f"    Valor    : {g_val}  {optimo}")

    print()
    print("─" * 60)
    print("CONCLUSIÓN")
    print("─" * 60)
    print(f"  Valor óptimo (PD): {max_val}")
    print()
    print("  El enfoque voraz falla en 0/1 Knapsack porque al tomar")
    print("  decisiones locales óptimas (p.ej. el item con mejor")
    print("  relación v/w) puede desperdiciar capacidad y perder")
    print("  combinaciones globalmente mejores.")
    print()
    print("  La PD garantiza el óptimo global evaluando TODAS las")
    print("  subcombinaciones posibles mediante la tabla dp[i][w].")
