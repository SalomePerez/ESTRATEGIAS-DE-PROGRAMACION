# ESTRATEGIAS DE PROGRAMACIÓN

Taller de aplicación y comparación de estrategias de diseño de algoritmos.

---

## Estructura del repositorio

```
├── algoritmos_voraces/
│   ├── punto5_mochila_fraccionable.py     # Punto 5: mochila fraccionable (3 heurísticas)
│   └── punto6_red_fibra_optica.py         # Punto 6: red MST con Kruskal
│
└── programacion_dinamica/
    ├── punto7_shortest_path_grid.py       # Punto 7: camino mínimo en matriz (O(n) espacio)
    └── punto8_knapsack_01.py              # Punto 8: mochila 0/1 con PD
```

---

## Ejecución

```bash
# Requiere Python 3.10+
python algoritmos_voraces/punto5_mochila_fraccionable.py
python algoritmos_voraces/punto6_red_fibra_optica.py
python programacion_dinamica/punto7_shortest_path_grid.py
python programacion_dinamica/punto8_knapsack_01.py
```

---

## Punto 5 — Mochila Fraccionable (3 Heurísticas)

**Datos:** 5 items, capacidad 520 toneladas.

| Heurística | Criterio | ¿Óptima? |
|------------|----------|----------|
| Mayor valor total (q×v) | Tomar primero el más valioso | No siempre |
| Menor peso total (q×w) | Tomar primero el más liviano | No siempre |
| Mayor relación v/w | Tomar primero el más denso en valor | **Sí, siempre** |

**¿Por qué v/w es óptima?** Al poder fraccionar, siempre conviene maximizar el valor
por unidad de peso. Si un item no cabe completo, se toma la fracción exacta que quepa,
obteniendo el valor proporcional. Esto garantiza el óptimo global.

| Complejidad | Valor |
|-------------|-------|
| Temporal    | O(n log n) |
| Espacial    | O(n) |

---

## Punto 6 — Red de Fibra Óptica (Kruskal)

**Problema:** Conectar N municipios con costo mínimo sin formar ciclos (MST).

**Algoritmo Kruskal:**
1. Ordenar todas las aristas por costo.
2. Para cada arista, incluirla si no forma ciclo (verificado con Union-Find).
3. Terminar cuando el MST tenga N-1 aristas.

| Complejidad | Valor |
|-------------|-------|
| Temporal    | O(E log E) — dominado por el ordenamiento de aristas |
| Espacial    | O(N + E) |

**¿Por qué Voraz?** Kruskal elige en cada paso la arista más barata que no forme ciclo.
Esta decisión local es globalmente óptima por la propiedad del corte.

---

## Punto 7 — Shortest Path in Grid

**Problema:** Costo mínimo de `(0,0)` a `(m-1,n-1)` moviéndose derecha, abajo o diagonal.

**Relación de recurrencia:**
```
dp[i][j] = grid[i][j] + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
```

**Optimización O(n):** Se mantiene solo una fila `dp[]` que se actualiza fila por fila.

| Complejidad | Valor |
|-------------|-------|
| Temporal    | O(m × n) |
| Espacial    | O(n) |

---

## Punto 8 — Mochila 0/1

**Datos:** Items A-E, capacidad 8. **Solución óptima:** A+B+C → peso 8, valor **17**.

**Relación de recurrencia:**
```
dp[i][w] = max(dp[i-1][w],  dp[i-1][w - peso[i]] + valor[i])
```

| Complejidad | Valor |
|-------------|-------|
| Temporal    | O(n × W) |
| Espacial    | O(n × W) |

**¿Por qué falla el voraz?** Al no poder fraccionar, tomar el item con mejor ratio v/w
puede desperdiciar capacidad y bloquear combinaciones globalmente mejores. La PD evalúa
todas las subcombinaciones posibles garantizando el óptimo.

---

## Herramienta IA utilizada

**Kiro** (Amazon Kiro IDE) — Se utilizó para generar la estructura base de los
algoritmos, la documentación y los casos de prueba. Cada solución fue revisada
y verificada manualmente mediante pruebas de escritorio.
