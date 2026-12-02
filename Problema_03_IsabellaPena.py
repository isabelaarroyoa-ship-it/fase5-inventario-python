"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (Código: 213022)
Grupo: 213022_220
Fase 5 - Evaluación Final POA
Estudiante: Isabella Peña Arroyo

Problema 3: Herramienta de inventario para determinar los artículos
que necesitan ser reabastecidos y la cantidad exacta a pedir.
"""


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Determina la cantidad exacta a pedir para un artículo según su stock."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def mostrar_reporte_reabastecimiento(inventario):
    """Recorre la matriz de inventario y muestra la cantidad a pedir por artículo."""
    print("=== REPORTE DE REABASTECIMIENTO DE INVENTARIO ===")
    print(f"{'Código':<8} | {'Artículo':<20} | {'Stock Actual':>12} | {'Stock Mínimo':>12} | {'Cantidad a Pedir':>16}")
    print("-" * 80)

    for articulo in inventario:
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"{codigo:<8} | {nombre:<20} | {stock_actual:>12} | {stock_minimo:>12} | {cantidad_pedir:>16}")


def main():
    # Matriz con formato:
    # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART001", "Teclado USB", 8, 15],
        ["ART002", "Mouse Óptico", 20, 10],
        ["ART003", "Monitor 24 pulgadas", 5, 5],
        ["ART004", "Cable HDMI", 3, 12],
        ["ART005", "Audífonos", 14, 20],
    ]

    mostrar_reporte_reabastecimiento(inventario)


if __name__ == "__main__":
    main()
