# Sistema de control de ventas e inventario

Programa de consola en Python, hecho con programación orientada a objetos, para controlar un pequeño negocio. Permite registrar productos con su costo, precio y stock, anotar ventas y gastos, y ver cuánto se ganó realmente (ganancia de las ventas menos los gastos).

Proyecto final de la preparación para Jala University.

## Cómo ejecutarlo

1. Instalar **Python 3** (se recomienda 3.10 o superior) y **Visual Studio Code** con la extensión de Python.
2. Descargar o clonar este repositorio y abrir la carpeta en VS Code.
3. Abrir una terminal en esa carpeta y ejecutar:

```
python main.py
```

No necesita instalar ninguna librería. Todo el programa está en un solo archivo (`main.py`).

> Los datos viven solo en la memoria mientras el programa está abierto. Al cerrarlo, se borran.

## Reglas

Lo que **sí se puede** hacer:

1. Agregar varios productos seguidos con su costo, precio y stock.
2. Vender un producto si hay stock suficiente.
3. Reponer stock de un producto que ya existe.
4. Registrar gastos del negocio.
5. Cambiar el precio de un producto, y ver productos, ventas, gastos y el resumen.

Lo que **NO se permite**:

1. No se puede vender si no hay stock suficiente.
2. No se puede vender, reponer ni agregar una cantidad menor o igual a 0.
3. No se puede agregar un producto con nombre vacío o repetido (sin distinguir mayúsculas).
4. El costo y el precio deben ser mayores que 0.
5. No se puede registrar un gasto con descripción vacía o monto menor o igual a 0.
6. No se puede operar con un producto que no existe.
7. Los números se validan antes de usarse; si el usuario escribe letras, el programa vuelve a preguntar.
8. Si el precio queda por debajo del costo, el programa avisa que se vende con pérdida, pero lo permite.

Cálculo de la ganancia: `ganancia de ventas = ventas totales - costo de lo vendido` y `ganancia neta = ganancia de ventas - gastos totales`.

## Cómo se usa

Ejemplo real de una ejecución (el menú se repite después de cada acción; aquí se muestra completo solo la primera vez):

```
===== SISTEMA DE NEGOCIO =====
1. Agregar producto
2. Registrar venta
3. Reponer stock
4. Registrar gasto
5. Ver productos
6. Ver resumen
7. Cambiar precio de un producto
8. Ver ventas y gastos
0. Salir
Elige una opcion: 1
Agrega los productos uno tras otro.
Para terminar, deja el nombre vacio y presiona Enter.

Nombre del producto: Papas
Costo unitario (Bs): 4.50
Precio de venta (Bs): 5.50
Stock inicial: 20
Producto 'Papas' agregado correctamente.

Nombre del producto: Pipocas
Costo unitario (Bs): 2
Precio de venta (Bs): 3
Stock inicial: 30
Producto 'Pipocas' agregado correctamente.

Nombre del producto:

(vuelve al menú)
Elige una opcion: 5

--- Productos ---
Papas | costo: 4.50 Bs | precio: 5.50 Bs | stock: 20
Pipocas | costo: 2.00 Bs | precio: 3.00 Bs | stock: 30

Elige una opcion: 2
Nombre del producto: papas
Cantidad a vender: 10
Venta registrada:
10 x Papas | total: 55.00 Bs | ganancia: 10.00 Bs

Elige una opcion: 2
Nombre del producto: papas
Cantidad a vender: 100
Error: no se puede vender. Stock disponible: 10.

Elige una opcion: 4
Descripcion del gasto: Compra de bolsas
Monto (Bs): 5
Gasto registrado correctamente.

Elige una opcion: 6

--- Resumen del negocio ---
Ventas totales:   55.00 Bs
Costo vendido:    45.00 Bs
Ganancia ventas:  10.00 Bs
Gastos totales:   5.00 Bs
Ganancia neta:    5.00 Bs

Elige una opcion: 9
Opcion no valida, intenta de nuevo.

Elige una opcion: 0
Hasta luego.
```

En el ejemplo se ve la regla que no se permite: al intentar vender 100 unidades cuando solo quedan 10, el programa avisa del error y no modifica nada.

## Diagrama UML

![Diagrama UML](diagrama_uml.png)

## Las clases

- **SistemaNegocio:** es la clase principal; coordina los productos, ventas y gastos, y contiene la caja.
- **Venta:** representa una venta de cierta cantidad de un producto y calcula su total, su costo y su ganancia.
- **Producto:** representa un producto del inventario con su costo, precio y stock.
- **Gasto:** representa un gasto del negocio con su descripción y su monto.
- **Caja:** lleva las cuentas del negocio: ventas totales, costo vendido, gastos y ganancia neta.

## Las relaciones

- **Composición `SistemaNegocio` ◆ `Caja`:** la `Caja` se crea dentro del `__init__` de `SistemaNegocio` (`self.caja = Caja()`). Si se borra el negocio, la caja ya no tiene sentido, porque sus cuentas son las de ese negocio.
- **Agregación `Venta` ◇ `Producto`:** el `Producto` se crea afuera y se pasa al `__init__` de `Venta` (`Venta(producto, cantidad)`). Si se borra la venta, el producto sigue existiendo en el inventario.
- **Asociaciones:** `SistemaNegocio` guarda listas de `Producto`, `Venta` y `Gasto` que arrancan vacías y se llenan después con `.append()`, por eso no son agregación ni composición.
- **Dependencia `Caja` ⇢ `Venta`:** `Caja` recibe una `Venta` en `sumar_venta(venta)` para sumar sus montos, pero no la guarda.

## Autor

Jose Miguel Villaneuva Quispe
