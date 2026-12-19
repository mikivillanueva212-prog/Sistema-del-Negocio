 # ==========================================================
# SISTEMA DE CONTROL DE VENTAS E INVENTARIO PARA UN PEQUENO NEGOCIO
# Programa de consola con programacion orientada a objetos
# ==========================================================


# ---------------------- CLASES ----------------------------
# Orden: de la mas grande (el "todo") a la mas pequena (las partes)

class SistemaNegocio:
    """Organiza todo el negocio: productos, ventas, gastos y la caja."""

    def __init__(self):
        self.productos = []
        self.gastos = []
        self.ventas = []
        self.caja = Caja()  # COMPOSICION: la Caja se crea adentro

    # ---- METODOS QUE DEVUELVEN ----
    def buscar_producto(self, nombre):
        for producto in self.productos:
            if producto.nombre.lower() == nombre.strip().lower():
                return producto
        return None

    # ---- METODOS QUE CAMBIAN ----
    def agregar_producto(self, nombre, costo, precio, stock):
        if nombre.strip() == "":
            print("Error: el nombre no puede estar vacio.")
            return False
        if self.buscar_producto(nombre) is not None:
            print(f"Error: ya existe el producto '{nombre}'.")
            return False
        if costo <= 0 or precio <= 0:
            print("Error: el costo y el precio deben ser mayores que 0.")
            return False
        if stock <= 0:
            print("Error: el stock inicial debe ser mayor que 0.")
            return False
        producto = Producto(nombre.strip(), costo, precio, stock)
        self.productos.append(producto)
        if precio < costo:
            print("Aviso: estas vendiendo con perdida (precio menor al costo).")
        return True

    def procesar_venta(self, nombre, cantidad):
        producto = self.buscar_producto(nombre)
        if producto is None:
            print(f"Error: no existe el producto '{nombre}'.")
            return False
        if cantidad <= 0:
            print("Error: la cantidad debe ser mayor que 0.")
            return False
        if not producto.hay_stock(cantidad):
            print(f"Error: no se puede vender. Stock disponible: {producto.stock}.")
            return False
        producto.descontar_stock(cantidad)
        venta = Venta(producto, cantidad)  # AGREGACION: el producto ya existia
        self.ventas.append(venta)
        self.caja.sumar_venta(venta)       # camino con puntos: self.caja.metodo()
        print("Venta registrada:")
        venta.mostrar()
        return True

    def reponer_producto(self, nombre, cantidad):
        producto = self.buscar_producto(nombre)
        if producto is None:
            print(f"Error: no existe el producto '{nombre}'.")
            return False
        if cantidad <= 0:
            print("Error: la cantidad debe ser mayor que 0.")
            return False
        producto.reponer_stock(cantidad)
        return True

    def cambiar_precio(self, nombre, nuevo_precio):
        producto = self.buscar_producto(nombre)
        if producto is None:
            print(f"Error: no existe el producto '{nombre}'.")
            return False
        if nuevo_precio <= 0:
            print("Error: el precio debe ser mayor que 0.")
            return False
        if nuevo_precio < producto.costo_unitario:
            print("Aviso: el nuevo precio es menor al costo.")
        producto.precio_venta = nuevo_precio
        return True

    def registrar_gasto(self, descripcion, monto):
        if descripcion.strip() == "":
            print("Error: la descripcion no puede estar vacia.")
            return False
        if monto <= 0:
            print("Error: el monto debe ser mayor que 0.")
            return False
        gasto = Gasto(descripcion.strip(), monto)
        self.gastos.append(gasto)
        self.caja.sumar_gasto(gasto.monto)
        return True

    # ---- METODOS QUE MUESTRAN ----
    def mostrar_productos(self):
        if len(self.productos) == 0:
            print("No hay productos registrados.")
            return
        print("\n--- Productos ---")
        for producto in self.productos:
            producto.mostrar()

    def mostrar_ventas(self):
        if len(self.ventas) == 0:
            print("Todavia no hay ventas.")
            return
        print("\n--- Ventas realizadas ---")
        for venta in self.ventas:
            venta.mostrar()

    def mostrar_gastos(self):
        if len(self.gastos) == 0:
            print("Todavia no hay gastos.")
            return
        print("\n--- Gastos ---")
        for gasto in self.gastos:
            gasto.mostrar()

    def mostrar_resumen(self):
        print("\n--- Resumen del negocio ---")
        self.caja.mostrar()


class Venta:
    """Una venta: recibe un Producto que ya existe y la cantidad vendida."""

    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad

    def total(self):
        # camino con puntos: self.producto.precio_venta
        return round(self.cantidad * self.producto.precio_venta, 2)

    def costo(self):
        return round(self.cantidad * self.producto.costo_unitario, 2)

    def ganancia(self):
        return round(self.total() - self.costo(), 2)

    def mostrar(self):
        print(f"{self.cantidad} x {self.producto.nombre} | "
              f"total: {self.total():.2f} Bs | ganancia: {self.ganancia():.2f} Bs")


class Producto:
    """Un producto que esta en el inventario."""

    def __init__(self, nombre, costo_unitario, precio_venta, stock):
        self.nombre = nombre
        self.costo_unitario = costo_unitario
        self.precio_venta = precio_venta
        self.stock = stock

    def hay_stock(self, cantidad):
        return cantidad > 0 and self.stock >= cantidad

    def descontar_stock(self, cantidad):
        self.stock -= cantidad

    def reponer_stock(self, cantidad):
        self.stock += cantidad

    def mostrar(self):
        print(f"{self.nombre} | costo: {self.costo_unitario:.2f} Bs | "
              f"precio: {self.precio_venta:.2f} Bs | stock: {self.stock}")


class Gasto:
    """Un gasto del negocio."""

    def __init__(self, descripcion, monto):
        self.descripcion = descripcion
        self.monto = round(monto, 2)

    def detalle(self):
        return f"{self.descripcion} - {self.monto:.2f} Bs"

    def mostrar(self):
        print(self.detalle())


class Caja:
    """Lleva las cuentas del negocio. Pertenece al SistemaNegocio."""

    def __init__(self):
        self.total_ventas = 0.0
        self.costo_vendido = 0.0
        self.total_gastos = 0.0

    def sumar_venta(self, venta):
        self.total_ventas += venta.total()
        self.costo_vendido += venta.costo()

    def sumar_gasto(self, monto):
        self.total_gastos += monto

    def ganancia_ventas(self):
        return round(self.total_ventas - self.costo_vendido, 2)

    def ganancia_neta(self):
        return round(self.ganancia_ventas() - self.total_gastos, 2)

    def mostrar(self):
        print(f"Ventas totales:   {self.total_ventas:.2f} Bs")
        print(f"Costo vendido:    {self.costo_vendido:.2f} Bs")
        print(f"Ganancia ventas:  {self.ganancia_ventas():.2f} Bs")
        print(f"Gastos totales:   {self.total_gastos:.2f} Bs")
        print(f"Ganancia neta:    {self.ganancia_neta():.2f} Bs")


# ------------------- PROGRAMA PRINCIPAL -------------------

def leer_entero(mensaje):
    texto = input(mensaje).strip()
    while not texto.isdigit():
        print("Error: escribe un numero entero (ejemplo: 10).")
        texto = input(mensaje).strip()
    return int(texto)


def leer_decimal(mensaje):
    texto = input(mensaje).strip().replace(",", ".")
    while not texto.replace(".", "", 1).isdigit():
        print("Error: escribe un numero valido (ejemplo: 4.50).")
        texto = input(mensaje).strip().replace(",", ".")
    return float(texto)


negocio = SistemaNegocio()

while True:
    print("\n===== SISTEMA DE NEGOCIO =====")
    print("1. Agregar producto")
    print("2. Registrar venta")
    print("3. Reponer stock")
    print("4. Registrar gasto")
    print("5. Ver productos")
    print("6. Ver resumen")
    print("7. Cambiar precio de un producto")
    print("8. Ver ventas y gastos")
    print("0. Salir")
    opcion = input("Elige una opcion: ").strip()

    if opcion == "1":
        print("Agrega los productos uno tras otro.")
        print("Para terminar, deja el nombre vacio y presiona Enter.")
        while True:
            nombre = input("\nNombre del producto: ")
            if nombre.strip() == "":
                break
            if negocio.buscar_producto(nombre) is not None:
                print(f"Error: ya existe el producto '{nombre.strip()}'.")
                continue
            costo = leer_decimal("Costo unitario (Bs): ")
            precio = leer_decimal("Precio de venta (Bs): ")
            stock = leer_entero("Stock inicial: ")
            while stock <= 0:
                print("Error: el stock inicial debe ser mayor que 0.")
                stock = leer_entero("Stock inicial: ")
            if negocio.agregar_producto(nombre, costo, precio, stock):
                print(f"Producto '{nombre.strip()}' agregado correctamente.")
    elif opcion == "2":
        nombre = input("Nombre del producto: ")
        cantidad = leer_entero("Cantidad a vender: ")
        negocio.procesar_venta(nombre, cantidad)
    elif opcion == "3":
        nombre = input("Nombre del producto: ")
        cantidad = leer_entero("Cantidad a reponer: ")
        if negocio.reponer_producto(nombre, cantidad):
            producto = negocio.buscar_producto(nombre)
            print(f"Stock actualizado: {producto.stock} unidades.")
    elif opcion == "4":
        descripcion = input("Descripcion del gasto: ")
        monto = leer_decimal("Monto (Bs): ")
        if negocio.registrar_gasto(descripcion, monto):
            print("Gasto registrado correctamente.")
    elif opcion == "5":
        negocio.mostrar_productos()
    elif opcion == "6":
        negocio.mostrar_resumen()
    elif opcion == "7":
        nombre = input("Nombre del producto: ")
        nuevo_precio = leer_decimal("Nuevo precio de venta (Bs): ")
        if negocio.cambiar_precio(nombre, nuevo_precio):
            print("Precio actualizado correctamente.")
    elif opcion == "8":
        negocio.mostrar_ventas()
        negocio.mostrar_gastos()
    elif opcion == "0":
        print("Hasta luego.")
        break
    else:
        print("Opcion no valida, intenta de nuevo.")
