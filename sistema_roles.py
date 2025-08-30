from repositorios_completos import Repositorios
from datetime import datetime

USUARIOS = {
    "admin": {"password": "123", "rol": "SUPERADMIN"},
    "compras": {"password": "123", "rol": "COMPRAS"},
    "ventas": {"password": "123", "rol": "VENTAS"}
}


def submenu_crud(repo, role, name,
                 allow_create=False, allow_update=False, allow_delete=False):
    """
    repo: repositorio (instancia de BaseRepository)
    permisos: booleans
    """
    while True:
        print(f"\n--- CRUD {name} ---")
        print("1. Listar")
        if allow_create: print("2. Agregar")
        if allow_update: print("3. Actualizar")
        if allow_delete: print("4. Eliminar")
        print("0. Volver")
        op = input("Opción: ").strip()

        if op == "1":
            items = repo.list()
            if not items:
                print("No hay registros.")
            else:
                for it in items:
                    print(it)
        elif op == "2" and allow_create:
            datos = {}
            print("Ingrese valores para los campos (vacío para usar automático si aplica):")
            for f in repo.fields:
                val = input(f"{f}: ").strip()
                datos[f] = val
            ok, msg = repo.add(datos)
            print(msg)
        elif op == "3" and allow_update:
            key = input(f"Ingrese {repo.id_field} a actualizar: ").strip()
            if not repo.exists(key):
                print("No existe.")
            else:
                nuevos = {}
                for f in repo.fields:
                    val = input(f"{f} (nuevo, ENTER para mantener): ").strip()
                    if val == "":
                        actuales = repo.get(key)
                        nuevos[f] = actuales[f]
                    else:
                        nuevos[f] = val
                ok, msg = repo.update(key, nuevos)
                print(msg)
        elif op == "4" and allow_delete:
            key = input(f"Ingrese {repo.id_field} a eliminar: ").strip()
            ok, msg = repo.delete(key)
            print(msg)
        elif op == "0":
            break
        else:
            print("Opción inválida o sin permisos.")



def flujo_registrar_compra(repos, usuario_actual):

    if not repos.categorias.list():
        print("Debe registrar al menos una categoría antes de hacer compras.")
        return

    print("\n--- REGISTRAR COMPRA ---")
    id_empleado = input("ID Empleado encargado: ").strip()
    nit_prov = input("NIT Proveedor: ").strip()
    if not repos.proveedores.exists(nit_prov):
        print(" Proveedor no existe. Registre al proveedor primero.")
        return

    id_compra = str(len(repos.compras.list()) + 1)
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_compra = 0.0
    detalles = []

    while True:
        print("\nProductos actuales:")
        for p in repos.productos.list():
            print(p)
        id_prod = input("IDProducto a comprar (ENTER para finalizar): ").strip()
        if id_prod == "":
            break
        if not repos.productos.exists(id_prod):
            print("Producto no existe. Debe registrarlo antes (SUPERADMIN o COMPRAS).")
            continue
        try:
            cantidad = int(input("Cantidad: "))
            precio_unit = float(input("Precio unitario compra: "))
        except Exception:
            print("Entrada inválida (cantidad/precio). Intente de nuevo.")
            continue
        subtotal = cantidad * precio_unit
        total_compra += subtotal

        repos.productos.change_stock(id_prod, cantidad)

        detalle_id = str(len(repos.detalle_compras.list()) + 1)
        detalle = {
            "IDDetalleCompra": detalle_id,
            "IDCompra": id_compra,
            "IDProducto": id_prod,
            "Cantidad": str(cantidad),
            "Subtotal": str(subtotal),
            "FechaCaducidad": input("FechaCaducidad (YYYY-MM-DD o vacío): ").strip()
        }
        repos.detalle_compras.add(detalle)
        detalles.append(detalle)
        print(f"Detalle agregado: {detalle}")

    if detalles:
        compra = {
            "IDCompra": id_compra,
            "FechaIngreso": fecha,
            "IDEmpleado": id_empleado,
            "NIT": nit_prov,
            "Total": str(total_compra)
        }
        repos.compras.add(compra)
        print("Compra registrada:", compra)
    else:
        print("No se registró ninguna compra.")


def flujo_registrar_venta(repos, usuario_actual, role):
    if not repos.categorias.list():
        print("Debe existir al menos una categoría antes de vender.")
        return

    print("\n--- REGISTRAR VENTA ---")
    id_empleado = input("ID Empleado (vendedor): ").strip()
    nit_cliente = input("NIT Cliente: ").strip()
    if not repos.clientes.exists(nit_cliente):
        if role == "VENTAS" or role == "SUPERADMIN":
            resp = input("Cliente no existe. ¿Desea registrarlo ahora? (s/n): ").strip().lower()
            if resp == "s":
                nombre = input("Nombre cliente: ").strip()
                direccion = input("Direccion: ").strip()
                telefono = input("Telefono: ").strip()
                correo = input("Correo: ").strip()
                repos.clientes.add({
                    "NIT": nit_cliente, "Nombre": nombre, "Direccion": direccion, "Telefono": telefono, "Correo": correo
                })
                print("Cliente registrado.")
            else:
                print("Venta cancelada (cliente requerido).")
                return
        else:
            print("Venta cancelada (cliente no existe y no tiene permiso para crear).")
            return

    id_venta = str(len(repos.ventas.list()) + 1)
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    total_venta = 0.0
    detalles = []

    while True:
        print("\nProductos actuales:")
        for p in repos.productos.list():
            print(p)
        id_prod = input("IDProducto a vender (ENTER para finalizar): ").strip()
        if id_prod == "":
            break
        prod = repos.productos.get(id_prod)
        if not prod:
            print("Producto no existe.")
            continue
        try:
            cantidad = int(input("Cantidad: "))
        except:
            print("Cantidad inválida.")
            continue
        if int(prod["Stock"]) < cantidad:
            print(f" Stock insuficiente (disponible: {prod['Stock']})")
            continue
        precio_unit = float(prod["Precio"]) if prod.get("Precio") else 0.0
        subtotal = cantidad * precio_unit
        total_venta += subtotal

        repos.productos.change_stock(id_prod, -cantidad)

        detalle_id = str(len(repos.detalle_ventas.list()) + 1)
        detalle = {
            "IDDetalleVenta": detalle_id,
            "IDVenta": id_venta,
            "IDProducto": id_prod,
            "Cantidad": str(cantidad),
            "Subtotal": str(subtotal)
        }
        repos.detalle_ventas.add(detalle)
        detalles.append(detalle)
        print(f"Detalle venta agregado: {detalle}")

    if detalles:
        venta = {
            "IDVenta": id_venta,
            "Fecha": fecha,
            "IDEmpleado": id_empleado,
            "NIT": nit_cliente,
            "Total": str(total_venta)
        }
        repos.ventas.add(venta)
        print(" Venta registrada:", venta)
    else:
        print("No se registró ninguna venta.")



def main_menu():
    repos = Repositorios()

    print("=== SISTEMA INVENTARIO ===")
    usuario = input("Usuario: ").strip()
    pwd = input("Contraseña: ").strip()

    user = None
    empleados_list = repos.empleados.list()
    for e in empleados_list:
        if e["Usuario"] == usuario and e["Password"] == pwd:
            user = e
            break
    if user is None:
        if usuario == "admin" and pwd == "123":
            role = "SUPERADMIN"
        elif usuario == "compras" and pwd == "123":
            role = "COMPRAS"
        elif usuario == "ventas" and pwd == "123":
            role = "VENTAS"
        else:
            print("Credenciales inválidas.")
            return
    else:
        role = user["Rol"].upper()

    print(f"Bienvenido ({role})")

    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Ver Productos")
        print("2. Ver Compras")
        print("3. Ver Ventas")
        print("4. Ver Clientes")
        if role in ["SUPERADMIN", "COMPRAS"]:
            print("5. CRUD Categorías")
            print("6. CRUD Productos")
            print("7. CRUD Proveedores")
        if role == "SUPERADMIN":
            print("8. CRUD Empleados")
        if role in ["SUPERADMIN", "COMPRAS"]:
            print("9. Registrar Compra")
        if role in ["SUPERADMIN", "VENTAS"]:
            print("10. Registrar Venta")
        print("0. Salir")

        op = input("Opción: ").strip()

        if op == "1":
            for p in repos.productos.list():
                print(p)
        elif op == "2":
            for c in repos.compras.list():
                print(c)
            print("Detalles de compras:")
            for d in repos.detalle_compras.list():
                print(d)
        elif op == "3":
            for v in repos.ventas.list():
                print(v)
            print("Detalles de ventas:")
            for dv in repos.detalle_ventas.list():
                print(dv)
        elif op == "4":
            for cl in repos.clientes.list():
                print(cl)
        elif op == "5" and role in ["SUPERADMIN", "COMPRAS"]:
            submenu_crud(repos.categorias, role, "Categorías",
                         allow_create=True, allow_update=True, allow_delete=True)
        elif op == "6" and role in ["SUPERADMIN", "COMPRAS"]:
            submenu_crud(repos.productos, role, "Productos",
                         allow_create=True, allow_update=True, allow_delete=True)
        elif op == "7" and role in ["SUPERADMIN", "COMPRAS"]:
            submenu_crud(repos.proveedores, role, "Proveedores",
                         allow_create=True, allow_update=True, allow_delete=True)
        elif op == "8" and role == "SUPERADMIN":
            submenu_crud(repos.empleados, role, "Empleados",
                         allow_create=True, allow_update=True, allow_delete=True)
        elif op == "9" and role in ["SUPERADMIN", "COMPRAS"]:
            flujo_registrar_compra(repos, usuario)
        elif op == "10" and role in ["SUPERADMIN", "VENTAS"]:
            flujo_registrar_venta(repos, usuario, role)
        elif op == "0":
            print("Saliendo...")
            break
        else:
            print("Opción inválida o sin permisos.")


if __name__ == "__main__":
    main_menu()
