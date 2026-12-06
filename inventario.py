"""Calcula las cantidades que se deben solicitar para reponer el inventario."""

INVENTARIO = [
    {"codigo": "A001", "nombre": "Cuaderno", "stock_actual": 8, "stock_minimo": 10},
    {"codigo": "A002", "nombre": "Lapiz", "stock_actual": 15, "stock_minimo": 12},
    {"codigo": "A003", "nombre": "Borrador", "stock_actual": 3, "stock_minimo": 8},
    {"codigo": "A004", "nombre": "Regla", "stock_actual": 6, "stock_minimo": 6},
    {"codigo": "A005", "nombre": "Marcador", "stock_actual": 2, "stock_minimo": 5},
]


def cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve lo necesario para alcanzar el minimo, o cero si ya se cumple."""
    return stock_minimo - stock_actual if stock_actual < stock_minimo else 0


def lista_de_solicitud(inventario):
    return [
        {
            "nombre": articulo["nombre"],
            "cantidad_solicitada": cantidad_a_pedir(
                articulo["stock_actual"], articulo["stock_minimo"]
            ),
        }
        for articulo in inventario
    ]


if __name__ == "__main__":
    print("Lista de solicitud:")
    for solicitud in lista_de_solicitud(INVENTARIO):
        print(f"- {solicitud['nombre']}: {solicitud['cantidad_solicitada']}")
