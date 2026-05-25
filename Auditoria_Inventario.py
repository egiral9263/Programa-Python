# Módulo para determinar la cantidad exacta a pedir
def calcular_pedido(stock_actual, stock_minimo):
    # Si el Stock Actual es menor al Stock Mínimo, la cantidad a pedir es la diferencia
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    # Si el Stock Actual es suficiente (mayor o igual al Mínimo), la cantidad a pedir es cero
    else:
        return 0

# Matriz principal con 5 artículos requeridos
# Formato: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
inventario = [
    ["A001", "Teclado Mecánico", 12, 20],
    ["A002", "Mouse Inalámbrico", 30, 15],
    ["A003", "Monitor 24 pulgadas", 4, 10],
    ["A004", "Cable HDMI 2m", 50, 50],
    ["A005", "Audífonos con Micrófono", 8, 15]
]

print("--- REPORTE DE REABASTECIMIENTO DE INVENTARIO ---")

# Bucle para recorrer cada artículo en la matriz
for articulo in inventario:
    nombre_articulo = articulo[1]
    stock_actual = articulo[2]
    stock_minimo_req = articulo[3]
    
    # Llamada a la función
    cantidad_a_pedir = calcular_pedido(stock_actual, stock_minimo_req)
    
    # Salida esperada mostrando el nombre y la cantidad exacta a solicitar
    print(f"Artículo: {nombre_articulo} | Cantidad a solicitar: {cantidad_a_pedir}")