"""
Red de Fibra Óptica — Árbol de Expansión Mínima (Kruskal)
===========================================================
Problema: Conectar N municipios con el mínimo costo total de tendido
de fibra óptica, sin formar ciclos.

Algoritmo: Kruskal
    1. Ordenar todas las aristas por costo (menor a mayor).
    2. Recorrer las aristas en orden. Para cada arista (u, v, costo):
       - Si u y v están en componentes distintas (no forman ciclo),
         agregar la arista al MST y unir sus componentes.
       - Si ya están conectados, descartar la arista.
    3. Terminar cuando el MST tenga N-1 aristas.

Estructura de datos: Union-Find (Disjoint Set Union) para detectar ciclos
en O(α(n)) ≈ O(1) amortizado.

Complejidad temporal: O(E log E)
    - Ordenar aristas: O(E log E)  ← dominante
    - Union-Find: O(E · α(N)) ≈ O(E)
    donde E = número de aristas, N = número de municipios.

Complejidad espacial: O(N + E)
    - Union-Find: O(N)
    - Lista de aristas: O(E)

¿Por qué Algoritmo Voraz y no otra estrategia?
    Kruskal es voraz: en cada paso elige la arista de menor costo que no
    forme un ciclo. Esta decisión local es globalmente óptima porque:
    - El MST siempre incluye la arista de menor costo que conecta dos
      componentes distintas (propiedad del corte).
    - Agregar la arista más barata disponible nunca puede empeorar el MST.
    D&V y PD no aplican: no hay subproblemas solapados ni partición natural.

Herramienta IA utilizada: Kiro (Amazon Kiro IDE)
"""


class UnionFind:
    """
    Estructura Union-Find con compresión de caminos y unión por rango.
    Permite detectar ciclos en O(α(n)) ≈ O(1) amortizado.
    """

    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank   = [0] * n

    def find(self, x: int) -> int:
        """Encuentra la raíz del componente de x (con compresión de caminos)."""
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # compresión
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """
        Une los componentes de x e y.
        Retorna True si se unieron (estaban en componentes distintas),
        False si ya estaban en el mismo componente (formarían ciclo).
        """
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False  # mismo componente → ciclo
        # Unión por rango: el árbol más pequeño cuelga del más grande
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


def kruskal(n: int, aristas: list[tuple], nombres: list[str] = None
            ) -> tuple[int, list[tuple]]:
    """
    Calcula el Árbol de Expansión Mínima usando el algoritmo de Kruskal.

    Args:
        n:       Número de nodos (municipios).
        aristas: Lista de tuplas (u, v, costo) con índices 0-based.
        nombres: Nombres opcionales de los nodos.

    Returns:
        Tupla (costo_total, lista_de_aristas_del_MST).
    """
    if nombres is None:
        nombres = [str(i) for i in range(n)]

    # Paso 1: ordenar aristas por costo
    aristas_ordenadas = sorted(aristas, key=lambda e: e[2])

    uf = UnionFind(n)
    mst_aristas = []
    costo_total = 0

    print("  Procesando aristas (orden por costo):")
    print(f"  {'Arista':<25} {'Costo':>10}  {'Acción'}")
    print(f"  {'-'*55}")

    for u, v, costo in aristas_ordenadas:
        if len(mst_aristas) == n - 1:
            break  # MST completo

        if uf.union(u, v):
            mst_aristas.append((u, v, costo))
            costo_total += costo
            accion = "✓ INCLUIDA"
        else:
            accion = "✗ descartada (ciclo)"

        print(f"  {nombres[u]} — {nombres[v]:<20} {costo:>10,}  {accion}")

    return costo_total, mst_aristas


# ─────────────────────────────────────────────
#  PRUEBA DE ESCRITORIO
# ─────────────────────────────────────────────
#
# Municipios: Bogotá(0), Medellín(1), Cali(2), Bucaramanga(3), Manizales(4)
#
# Aristas ordenadas por costo:
#   Manizales-Cali:        80M
#   Bogotá-Manizales:     120M
#   Medellín-Manizales:   150M
#   Bogotá-Medellín:      200M
#   Bogotá-Bucaramanga:   250M
#   Medellín-Cali:        300M
#   Cali-Bucaramanga:     400M
#   Medellín-Bucaramanga: 500M
#   Bogotá-Cali:          600M
#
# Paso 1: Manizales-Cali (80M)
#   find(4)=4, find(2)=2 → distintos → INCLUIR
#   Componentes: {0},{1},{2,4},{3}
#
# Paso 2: Bogotá-Manizales (120M)
#   find(0)=0, find(4)=2 → distintos → INCLUIR
#   Componentes: {0,2,4},{1},{3}
#
# Paso 3: Medellín-Manizales (150M)
#   find(1)=1, find(4)=0 → distintos → INCLUIR
#   Componentes: {0,1,2,4},{3}
#
# Paso 4: Bogotá-Medellín (200M)
#   find(0)=0, find(1)=0 → MISMO → descartar (ciclo)
#
# Paso 5: Bogotá-Bucaramanga (250M)
#   find(0)=0, find(3)=3 → distintos → INCLUIR
#   Componentes: {0,1,2,3,4}  → MST completo (4 aristas para 5 nodos)
#
# Costo total: 80 + 120 + 150 + 250 = 600 millones ✓


if __name__ == "__main__":
    print("=" * 60)
    print("RED DE FIBRA ÓPTICA — Kruskal (MST)")
    print("=" * 60)

    # Municipios del departamento (índices 0-4)
    municipios = ["Bogotá", "Medellín", "Cali", "Bucaramanga", "Manizales"]

    # Aristas: (municipio_u, municipio_v, costo_en_millones_COP)
    aristas = [
        (0, 1, 200),   # Bogotá - Medellín
        (0, 2, 600),   # Bogotá - Cali
        (0, 3, 250),   # Bogotá - Bucaramanga
        (0, 4, 120),   # Bogotá - Manizales
        (1, 2, 300),   # Medellín - Cali
        (1, 3, 500),   # Medellín - Bucaramanga
        (1, 4, 150),   # Medellín - Manizales
        (2, 3, 400),   # Cali - Bucaramanga
        (2, 4,  80),   # Cali - Manizales
        (3, 4, 350),   # Bucaramanga - Manizales
    ]

    print(f"\nMunicipios: {municipios}")
    print(f"Número de conexiones posibles: {len(aristas)}")
    print()

    costo_total, mst = kruskal(len(municipios), aristas, municipios)

    print()
    print("─" * 60)
    print("ÁRBOL DE EXPANSIÓN MÍNIMA (MST):")
    print("─" * 60)
    for u, v, costo in mst:
        print(f"  {municipios[u]} — {municipios[v]}: ${costo:,}M")
    print(f"\n  Costo total mínimo: ${costo_total:,} millones de pesos")
    print(f"  Aristas en el MST: {len(mst)} (para {len(municipios)} municipios)")

    print()
    print("─" * 60)
    print("EJEMPLO 2 — Grafo pequeño para verificación")
    print("─" * 60)
    # Grafo clásico de 4 nodos
    nodos2 = ["A", "B", "C", "D"]
    aristas2 = [
        (0, 1, 10),
        (0, 2, 6),
        (0, 3, 5),
        (1, 3, 15),
        (2, 3, 4),
    ]
    costo2, mst2 = kruskal(4, aristas2, nodos2)
    print()
    print("  MST resultante:")
    for u, v, c in mst2:
        print(f"    {nodos2[u]} — {nodos2[v]}: {c}")
    print(f"  Costo total: {costo2}  (esperado: 19)")

    print()
    print("Complejidad temporal: O(E log E)")
    print("Complejidad espacial: O(N + E)")
