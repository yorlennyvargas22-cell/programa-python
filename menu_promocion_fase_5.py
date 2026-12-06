"""
Fase 5 - Evaluación Final POA
Problema: Menú de restaurante con promoción del 15 %.

Matriz del menú: [Nombre del producto, Categoría, Precio base]
"""

# ---------- Constantes de la promoción ----------
CATEGORIA_OBJETIVO = "Platos fuertes"
UMBRAL = 20000          # precio base mínimo (se exige que sea MAYOR)
DESCUENTO = 0.15        # 15 %

# ---------- Matriz del menú ----------
menu = [
    ["Bandeja paisa",      "Platos fuertes", 32000],
    ["Sopa de mondongo",   "Sopas",          18000],
    ["Churrasco",          "Platos fuertes", 38000],
    ["Pechuga a la plancha", "Platos fuertes", 19000],
    ["Jugo de mora",       "Bebidas",         6000],
    ["Limonada de coco",   "Bebidas",         9000],
    ["Tres leches",        "Postres",        12000],
]


# ---------- Módulo (función) ----------
def calcular_precio_final(categoria, precio_base):
    """Devuelve el precio final aplicando el 15 % si cumple las dos condiciones."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL:
        return precio_base * (1 - DESCUENTO)
    return precio_base


# ---------- Salida ----------
print(f"Promoción: {int(DESCUENTO * 100)} % en '{CATEGORIA_OBJETIVO}' "
      f"con precio base mayor a ${UMBRAL:,}\n")
print(f"{'Producto':<22}{'Precio base':>14}{'Precio final':>16}")
print("-" * 52)

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    marca = "  <- promoción" if precio_final != precio_base else ""
    print(f"{nombre:<22}{'$' + format(precio_base, ',.0f'):>14}"
          f"{'$' + format(precio_final, ',.0f'):>16}{marca}")