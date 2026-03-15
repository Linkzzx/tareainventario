# ==========================================
# SISTEMA DE GESTIÓN DE INVENTARIO Y PEDIDOS
# ==========================================

# --- BASES DE DATOS EN MEMORIA ---
# Listas que contendrán diccionarios con la información
inventario = [
    {"id": 1, "nombre": "Taladro Percutor", "precio": 45.50, "stock": 15},
    {"id": 2, "nombre": "Martillo de Galpón", "precio": 12.00, "stock": 30}
]
pedidos = []

# --- VARIABLES GLOBALES PARA AUTOINCREMENTO ---
siguiente_id_producto = 3
siguiente_id_pedido = 1


# ==========================================
# MÓDULO: INVENTARIO
# ==========================================

def registrar_producto():
    global siguiente_id_producto
    print("\n--- REGISTRAR NUEVO PRODUCTO ---")
    nombre = input("Nombre del producto: ")
    try:
        precio = float(input("Precio unitario: $"))
        stock = int(input("Cantidad en stock: "))
        
        nuevo_producto = {
            "id": siguiente_id_producto,
            "nombre": nombre,
            "precio": precio,
            "stock": stock
        }
        inventario.append(nuevo_producto)
        print(f"¡Éxito! Producto '{nombre}' registrado con el ID {siguiente_id_producto}.")
        siguiente_id_producto += 1
    except ValueError:
        print("Error: El precio debe ser un número decimal y el stock un número entero.")

def mostrar_inventario():
    print("\n--- LISTADO DE INVENTARIO ---")
    if not inventario:
        print("El inventario está vacío.")
        return
    
    print(f"{'ID':<5} | {'NOMBRE':<20} | {'PRECIO':<10} | {'STOCK':<5}")
    print("-" * 50)
    for prod in inventario:
        print(f"{prod['id']:<5} | {prod['nombre']:<20} | ${prod['precio']:<9.2f} | {prod['stock']:<5}")
    print("-" * 50)

def editar_producto():
    mostrar_inventario()
    if not inventario: return
    
    try:
        id_editar = int(input("\nIngrese el ID del producto a editar: "))
        for prod in inventario:
            if prod['id'] == id_editar:
                print(f"Editando: {prod['nombre']}")
                prod['nombre'] = input("Nuevo nombre (deje en blanco para no cambiar): ") or prod['nombre']
                
                nuevo_precio = input("Nuevo precio (deje en blanco para no cambiar): ")
                if nuevo_precio: prod['precio'] = float(nuevo_precio)
                
                nuevo_stock = input("Nuevo stock (deje en blanco para no cambiar): ")
                if nuevo_stock: prod['stock'] = int(nuevo_stock)
                
                print("¡Producto actualizado exitosamente!")
                return
        print("Error: No se encontró ningún producto con ese ID.")
    except ValueError:
        print("Error: Entrada inválida. Asegúrese de ingresar números donde corresponda.")

def eliminar_producto():
    mostrar_inventario()
    if not inventario: return
    
    try:
        id_eliminar = int(input("\nIngrese el ID del producto a eliminar: "))
        for i, prod in enumerate(inventario):
            if prod['id'] == id_eliminar:
                eliminado = inventario.pop(i)
                print(f"¡Éxito! Producto '{eliminado['nombre']}' eliminado del sistema.")
                return
        print("Error: No se encontró ningún producto con ese ID.")
    except ValueError:
        print("Error: Por favor, ingrese un número de ID válido.")


# ==========================================
# MÓDULO: PEDIDOS
# ==========================================

def registrar_pedido():
    global siguiente_id_pedido
    print("\n--- REGISTRAR NUEVO PEDIDO ---")
    mostrar_inventario()
    if not inventario:
        print("No se pueden hacer pedidos sin productos en el inventario.")
        return
    
    try:
        id_prod = int(input("\nIngrese el ID del producto a pedir: "))
        producto_encontrado = next((p for p in inventario if p['id'] == id_prod), None)
        
        if not producto_encontrado:
            print("Error: Producto no encontrado.")
            return
            
        cantidad = int(input(f"¿Cuántas unidades de '{producto_encontrado['nombre']}' desea pedir? (Stock: {producto_encontrado['stock']}): "))
        
        if cantidad > producto_encontrado['stock']:
            print("Error: No hay suficiente stock para completar el pedido.")
            return
            
        cliente = input("Nombre del cliente: ")
        
        # Descontar del inventario
        producto_encontrado['stock'] -= cantidad
        total = cantidad * producto_encontrado['precio']
        
        nuevo_pedido = {
            "id": siguiente_id_pedido,
            "producto": producto_encontrado['nombre'],
            "cantidad": cantidad,
            "cliente": cliente,
            "total": total
        }
        pedidos.append(nuevo_pedido)
        print(f"¡Pedido registrado! Total a pagar: ${total:.2f}. El stock ha sido actualizado.")
        siguiente_id_pedido += 1
        
    except ValueError:
        print("Error: Ingrese valores numéricos válidos para el ID y la cantidad.")

def mostrar_pedidos():
    print("\n--- LISTADO DE PEDIDOS ---")
    if not pedidos:
        print("No hay pedidos registrados.")
        return
    
    print(f"{'ID':<5} | {'CLIENTE':<15} | {'PRODUCTO':<20} | {'CANT':<5} | {'TOTAL':<10}")
    print("-" * 65)
    for ped in pedidos:
        print(f"{ped['id']:<5} | {ped['cliente']:<15} | {ped['producto']:<20} | {ped['cantidad']:<5} | ${ped['total']:<9.2f}")
    print("-" * 65)

def editar_pedido():
    mostrar_pedidos()
    if not pedidos: return
    
    try:
        id_editar = int(input("\nIngrese el ID del pedido a editar: "))
        for ped in pedidos:
            if ped['id'] == id_editar:
                print(f"Editando pedido de: {ped['cliente']}")
                ped['cliente'] = input("Nuevo nombre de cliente (deje en blanco para no cambiar): ") or ped['cliente']
                print("Nota: Para cambiar el producto o la cantidad, elimine el pedido y cree uno nuevo para no comprometer la lógica del stock.")
                print("¡Cliente actualizado exitosamente!")
                return
        print("Error: No se encontró ningún pedido con ese ID.")
    except ValueError:
        print("Error: Entrada inválida.")

def eliminar_pedido():
    mostrar_pedidos()
    if not pedidos: return
    
    try:
        id_eliminar = int(input("\nIngrese el ID del pedido a cancelar/eliminar: "))
        for i, ped in enumerate(pedidos):
            if ped['id'] == id_eliminar:
                eliminado = pedidos.pop(i)
                # Opcional: Devolver el stock al inventario
                for prod in inventario:
                    if prod['nombre'] == eliminado['producto']:
                        prod['stock'] += eliminado['cantidad']
                        break
                print(f"¡Éxito! Pedido de '{eliminado['cliente']}' eliminado. El stock fue devuelto al inventario.")
                return
        print("Error: No se encontró ningún pedido con ese ID.")
    except ValueError:
        print("Error: Por favor, ingrese un número de ID válido.")


# ==========================================
# MENÚ PRINCIPAL Y EJECUCIÓN
# ==========================================

def menu_principal():
    while True:
        print("\n" + "="*40)
        print("  SISTEMA DE GESTIÓN (INVENTARIO/PEDIDOS)")
        print("="*40)
        print("1. Registrar nuevo producto")
        print("2. Mostrar inventario")
        print("3. Editar producto")
        print("4. Eliminar producto")
        print("-" * 40)
        print("5. Registrar nuevo pedido")
        print("6. Mostrar pedidos")
        print("7. Editar pedido")
        print("8. Cancelar/Eliminar pedido")
        print("-" * 40)
        print("9. Salir del sistema")
        print("="*40)
        
        opcion = input("Seleccione una opción (1-9): ")
        
        if opcion == '1': registrar_producto()
        elif opcion == '2': mostrar_inventario()
        elif opcion == '3': editar_producto()
        elif opcion == '4': eliminar_producto()
        elif opcion == '5': registrar_pedido()
        elif opcion == '6': mostrar_pedidos()
        elif opcion == '7': editar_pedido()
        elif opcion == '8': eliminar_pedido()
        elif opcion == '9':
            print("\n¡Gracias por usar el sistema! Hasta luego.")
            break
        else:
            print("\nOpción no válida. Por favor, intente de nuevo.")

# Bloque de ejecución seguro
if __name__ == "__main__":
    menu_principal()