"""
Mochila Fraccionable — Algoritmo Voraz (3 Heurísticas)
=======================================================
Una empresa desea maximizar el valor de los objetos en un contenedor
sin exceder el peso máximo. Los objetos PUEDEN fraccionarse.

Peso máximo: 520 toneladas

Datos del problema:
    Item:       1    2    3    4    5
    Cantidad:   3    2    4    5    1   (q)
    Peso:     210  230  150   40  500   (w) toneladas por unidad
    Valor:     15   50   20   55  300   (v) valor por unidad

    Peso total disponible por item = q × w
    Valor total disponible por item = q × v

Heurísticas implementadas:
    1. Mayor valor total (q×v) primero
    2. Menor peso total (q×w) primero
    3. Mayor relación valor/peso (v/w) primero  ← ÓPTIMA para mochila fraccionable

Complejidad temporal: O(n log n)
    - Ordenar por criterio: O(n log n).
    - Recorrer items: O(n).

Complejidad espacial: O(n)
    - Almacenar los items y el resultado.

¿Por qué el enfoque voraz es óptimo para la mochila fraccionable?
    Porque al poder fraccionar los objetos, siempre conviene tomar primero
    el item con mayor densidad de valor (v/w). Si la mochila no puede
    contener un item completo, se toma la fracción que quepa, obteniendo
    exactamente el valor proporcional. Esto garantiza el óptimo global.
    
    En la mochila 0/1 (sin fraccionar), el voraz NO es óptimo porque
    tomar un item completo puede desperdiciar capacidad.

Herramienta IA utilizada: Kiro (Amazon Kiro IDE)
"""


def mochila_fraccionable(items: list[dict], capacidad: float,
                         criterio: str) -> tuple[float, list[dict]]:
    """
    Resuelve la mochila fraccionable con la heurística indicada.

    Args:
        items:     Lista de dicts con keys: nombre, peso_total, valor_total, ratio.
        capacidad: Peso máximo de la mochila.
        criterio:  'valor'  → mayor valor total primero
                   'peso'   → menor peso total primero
                   'ratio'  → mayor relación valor/peso primero (ÓPTIMO)

    Returns:
        Tupla (valor_total_obtenido, lista_de_selecciones).
        Cada selección es un dict con nombre, fraccion, peso_tomado, valor_obtenido.
    """
    if criterio == 'valor':
        ordenados = sorted(items, key=lambda x: x['valor_total'], reverse=True)
    elif criterio == 'peso':
        ordenados = sorted(items, key=lambda x: x['peso_total'])
    elif criterio == 'ratio':
        ordenados = sorted(items, key=lambda x: x['ratio'], reverse=True)
    else:
        raise ValueError(f"Criterio desconocido: {criterio}")

    capacidad_restante = capacidad
    valor_total = 0.0
    selecciones = []

    for item in ordenados:
        if capacidad_restante <= 0:
            break

        if item['peso_total'] <= capacidad_restante:
            # Tomar el item completo
            fraccion = 1.0
            peso_tomado   = item['peso_total']
            valor_obtenido = item['valor_total']
        else:
            # Tomar solo la fracción que cabe
            fraccion = capacidad_restante / item['peso_total']
            peso_tomado    = capacidad_restante
            valor_obtenido = item['valor_total'] * fraccion

        capacidad_restante -= peso_tomado
        valor_total        += valor_obtenido

        selecciones.append({
            'nombre':         item['nombre'],
            'fraccion':       fraccion,
            'peso_tomado':    peso_tomado,
            'valor_obtenido': valor_obtenido,
        })

    return valor_total, selecciones


def mostrar_resultado(criterio_nombre: str, valor: float,
                      selecciones: list[dict], capacidad: float) -> None:
    """Imprime los resultados de una heurística."""
    peso_usado = sum(s['peso_tomado'] for s in selecciones)
    print(f"\n  Heurística: {criterio_nombre}")
    print(f"  {'Item':<8} {'Fracción':>10} {'Peso tomado':>13} {'Valor obtenido':>16}")
    print(f"  {'-'*50}")
    for s in selecciones:
        frac_str = "100%" if s['fraccion'] == 1.0 else f"{s['fraccion']*100:.1f}%"
        print(f"  {s['nombre']:<8} {frac_str:>10} {s['peso_tomado']:>13.1f} {s['valor_obtenido']:>16.2f}")
    print(f"  {'-'*50}")
    print(f"  {'TOTAL':<8} {'':>10} {peso_usado:>13.1f} {valor:>16.2f}")
    print(f"  Capacidad usada: {peso_usado:.1f} / {capacidad}")


# ─────────────────────────────────────────────
#  PRUEBA DE ESCRITORIO (heurística ratio)
# ─────────────────────────────────────────────
#
# Datos reales del enunciado:
#   Item 1: q=3, w=210, v=15  → peso_total=630,  valor_total=45,  ratio=0.071
#   Item 2: q=2, w=230, v=50  → peso_total=460,  valor_total=100, ratio=0.217
#   Item 3: q=4, w=150, v=20  → peso_total=600,  valor_total=80,  ratio=0.133
#   Item 4: q=5, w=40,  v=55  → peso_total=200,  valor_total=275, ratio=1.375
#   Item 5: q=1, w=500, v=300 → peso_total=500,  valor_total=300, ratio=0.600
#
# Peso total disponible: 2390 ton >> capacidad 520 → las heurísticas SÍ difieren
#
# Items ordenados por ratio v/w (mayor a menor):
#   Item 4: ratio=1.375, peso_total=200, valor_total=275
#   Item 5: ratio=0.600, peso_total=500, valor_total=300
#   Item 2: ratio=0.217, peso_total=460, valor_total=100
#   Item 3: ratio=0.133, peso_total=600, valor_total=80
#   Item 1: ratio=0.071, peso_total=630, valor_total=45
#
# Capacidad = 520
#   Item 4: peso=200 ≤ 520 → tomar completo. Restante=320, valor=275
#   Item 5: peso=500 > 320 → fracción=320/500=0.64, valor=300×0.64=192
#   Restante=0 → STOP
#   Valor total = 275 + 192 = 467 ✓


if __name__ == "__main__":
    print("=" * 60)
    print("MOCHILA FRACCIONABLE — Algoritmo Voraz (3 Heurísticas)")
    print("=" * 60)

    # Datos del problema
    # Item: nombre, cantidad(q), peso_unitario(w), valor_unitario(v)
    datos = [
        {"nombre": "Item 1", "q": 3, "w": 210, "v": 15},
        {"nombre": "Item 2", "q": 2, "w": 230, "v": 50},
        {"nombre": "Item 3", "q": 4, "w": 150, "v": 20},
        {"nombre": "Item 4", "q": 5, "w":  40, "v": 55},
        {"nombre": "Item 5", "q": 1, "w": 500, "v": 300},
    ]
    capacidad = 520

    # Construir items con totales y ratio
    items = []
    for d in datos:
        peso_total  = d["q"] * d["w"]
        valor_total = d["q"] * d["v"]
        items.append({
            "nombre":      d["nombre"],
            "peso_total":  peso_total,
            "valor_total": valor_total,
            "ratio":       d["v"] / d["w"],  # ratio por unidad
        })

    print(f"\nCapacidad máxima: {capacidad} toneladas")
    print(f"\n{'Item':<8} {'q':>4} {'w':>6} {'v':>6} {'q×w':>8} {'q×v':>8} {'v/w':>8}")
    print("-" * 52)
    for d, it in zip(datos, items):
        print(f"{it['nombre']:<8} {d['q']:>4} {d['w']:>6} {d['v']:>6} "
              f"{it['peso_total']:>8} {it['valor_total']:>8} {it['ratio']:>8.3f}")

    peso_total_disponible = sum(it['peso_total'] for it in items)
    print(f"\nPeso total disponible: {peso_total_disponible} ton")
    print(f"Capacidad mochila:     {capacidad} ton")

    # Ejecutar las tres heurísticas
    heuristicas = [
        ('valor', 'Mayor valor total (q×v)'),
        ('peso',  'Menor peso total (q×w)'),
        ('ratio', 'Mayor relación valor/peso (v/w)  ← ÓPTIMA'),
    ]

    resultados = {}
    print("\n" + "=" * 60)
    print("RESULTADOS POR HEURÍSTICA")
    print("=" * 60)

    for clave, nombre in heuristicas:
        valor, selecciones = mochila_fraccionable(items, capacidad, clave)
        resultados[clave] = valor
        mostrar_resultado(nombre, valor, selecciones, capacidad)

    print("\n" + "=" * 60)
    print("COMPARACIÓN FINAL")
    print("=" * 60)
    for clave, nombre in heuristicas:
        print(f"  {nombre:<45}: {resultados[clave]:.2f}")

    print()
    print("CONCLUSIÓN:")
    print("  La heurística de mayor relación v/w es ÓPTIMA para la mochila")
    print("  fraccionable porque maximiza el valor por unidad de peso.")
    print("  Al poder fraccionar, siempre conviene 'llenar' la mochila con")
    print("  el item más denso en valor, y si no cabe completo, tomar la")
    print("  fracción exacta que quepa. Esto garantiza el óptimo global.")
    print()
    print("Complejidad temporal: O(n log n)")
    print("Complejidad espacial: O(n)")
