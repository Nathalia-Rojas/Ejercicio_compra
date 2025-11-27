print("--- ¡Bienvenido a Restaurante El Fogon! ---")
print("Aquí podras realizar tu pedido Online y calcular el descuento de tu compra.")

productos = {
    "1": {"nombre": "Carne a la Olla", "precio": 25.00},
    "2": {"nombre": "Pastel de Choclo", "precio": 20.00},
    "3": {"nombre": "Lomo a lo Pobre", "precio": 22.00},
    "4": {"nombre": "Ceviche", "precio": 18.00},
    "5": {"nombre": "Jugo Natural", "precio": 7.00}
}

carrito = []

print("\n--- ¡Selecciona los productos para tu carrito! ---")
print("Ingresa el NÚMERO del producto. Cuando termines, escribe '0'.")

print("\n--- Productos Disponibles ---")
for numero, info_producto in productos.items():
    print(f"{numero}. {info_producto['nombre']} - ${info_producto['precio']:.2f}")
print("--------------------------------")

while True:
    seleccion_cliente = input("Ingresa el número del producto (o '0' para terminar): ")

    if seleccion_cliente == '0':
        break
    elif seleccion_cliente in productos:
        carrito.append(productos[seleccion_cliente]['nombre'])
        print(f"'{productos[seleccion_cliente]['nombre']}' agregado al carrito.")
    else:
        print("¡Error! Ese número de producto no es válido. Intenta de nuevo o escribe '0'.")

print("\n--- Tu Carrito de Compras Actual ---")
if not carrito:
    print("Tu carrito está vacío.")
else:
    for item_carrito in carrito:
        print(f"- {item_carrito}")

print("--------------------------------")

es_cliente_frecuente = False
while True:
    respuesta_frecuente = input("¿Eres un cliente frecuente? (si/no): ")
    if respuesta_frecuente.lower() == 'si' or respuesta_frecuente.lower() == 'sí':
        es_cliente_frecuente = True
        break
    elif respuesta_frecuente.lower() == 'no':
        es_cliente_frecuente = False
        break
    else:
        print("Respuesta no válida. Por favor, escribe 'sí' o 'no'.")

es_dia_promocion_especial = False
while True:
    respuesta_promocion = input("¿Es hoy un día de promoción especial? (si/no): ")
    if respuesta_promocion.lower() == 'si' or respuesta_promocion.lower() == 'sí':
        es_dia_promocion_especial = True
        break
    elif respuesta_promocion.lower() == 'no':
        es_dia_promocion_especial = False
        break
    else:
        print("Respuesta no válida. Por favor, escribe 'sí' o 'no'.")

# Calcular total inicial de la compra y cantidad de productos
total_compra_bruto = 0.0
cantidad_total_productos = 0

precios_por_nombre = {info['nombre']: info['precio'] for info in productos.values()}

for nombre_producto_en_carrito in carrito:
    if nombre_producto_en_carrito in precios_por_nombre:
        precio_del_producto = precios_por_nombre[nombre_producto_en_carrito]
        total_compra_bruto = total_compra_bruto + precio_del_producto
        cantidad_total_productos = cantidad_total_productos + 1
    else:
        print(f"¡Atención! El producto '{nombre_producto_en_carrito}' no se encontró en nuestra lista de precios y no se agregó al total.")

# Calcular descuentos
descuento_acumulado_porcentaje = 0.0
DESCUENTO_MAXIMO = 0.30 # 30%

# Descuento por cantidad de productos
if cantidad_total_productos > 10:
    descuento_acumulado_porcentaje = descuento_acumulado_porcentaje + 0.10 # 10%

# Descuento por cliente frecuente
if es_cliente_frecuente:
    descuento_acumulado_porcentaje = descuento_acumulado_porcentaje + 0.05 # 5%

# Descuento por monto de compra
if total_compra_bruto > 500:
    descuento_acumulado_porcentaje = descuento_acumulado_porcentaje + 0.07 # 7%

# Descuento por día de promoción especial
if es_dia_promocion_especial:
    descuento_acumulado_porcentaje = descuento_acumulado_porcentaje + 0.15 # 15%

# máximo permitido 30%
excede_maximo = False
if descuento_acumulado_porcentaje > DESCUENTO_MAXIMO:
    excede_maximo = True
    descuento_final_aplicado = DESCUENTO_MAXIMO
else:
    descuento_final_aplicado = descuento_acumulado_porcentaje

monto_descontado = total_compra_bruto * descuento_final_aplicado
total_final = total_compra_bruto - monto_descontado

print("------------------------------------")
print("       RESUMEN FINAL DEL PEDIDO     ")
print(f"Precio antes de descuentos: ${total_compra_bruto:.2f}")

if excede_maximo:
    print(f"Descuento (limitado al 30%): {descuento_final_aplicado:.0%}")
    print(f"(El descuento original sin tope era de {descuento_acumulado_porcentaje:.0%})")
else:
    print(f"Descuento aplicado: {descuento_final_aplicado:.0%}")

print(f"Monto descontado: -${monto_descontado:.2f}")
print("-----------------------------------")
print(f"TOTAL A PAGAR: ${total_final:.2f}")
print("\n¡Gracias por tu compra en Restaurante El Fogon!")