from datetime import datetime

class BaseCRUD:
    def __init__(self, archivo):
        self.archivo = archivo

    def leer_todos(self):
        try:
            with open(self.archivo, "r") as f:
                return [line.strip().split(",") for line in f if line.strip()]
        except FileNotFoundError:
            return []

    def escribir_todos(self, registros):
        with open(self.archivo, "w") as f:
            for r in registros:
                f.write(",".join(r) + "\n")

    def listar(self):
        registros = self.leer_todos()
        if not registros:
            print(" No hay registros disponibles.")
        else:
            for r in registros:
                print(" | ".join(r))

class ClientesCRUD(BaseCRUD):
    def __init__(self):
        super().__init__("clientes.txt")

    def agregar(self):
        nit = input("NIT: ")
        registros = self.leer_todos()
        if any(r[0] == nit for r in registros):
            print(" Cliente ya existe.")
            return

        nombre = input("Nombre: ")
        direccion = input("Dirección: ")
        telefono = input("Teléfono: ")
        correo = input("Correo: ")
        registros.append([nit, nombre, direccion, telefono, correo])
        self.escribir_todos(registros)
        print(" Cliente agregado.")

    def buscar_por_nit(self, nit):
        registros = self.leer_todos()
        for r in registros:
            if r[0] == nit:
                return r
        return None


class EmpleadosCRUD(BaseCRUD):
    def __init__(self):
        super().__init__("empleados.txt")

    def agregar(self):
        emp_id = input("ID: ")
        registros = self.leer_todos()
        if any(r[0] == emp_id for r in registros):
            print(" Empleado ya existe.")
            return

        nombre = input("Nombre: ")
        rol = input("Rol (admin/compras/ventas): ")
        telefono = input("Teléfono: ")
        correo = input("Correo: ")
        registros.append([emp_id, nombre, rol, telefono, correo])
        self.escribir_todos(registros)
        print(" Empleado agregado.")


class ProveedoresCRUD(BaseCRUD):
    def __init__(self):
        super().__init__("proveedores.txt")

    def agregar(self):
        nit = input("NIT: ")
        registros = self.leer_todos()
        if any(r[0] == nit for r in registros):
            print(" Proveedor ya existe.")
            return

        nombre = input("Nombre: ")
        direccion = input("Dirección: ")
        telefono = input("Teléfono: ")
        correo = input("Correo: ")
        registros.append([nit, nombre, direccion, telefono, correo])
        self.escribir_todos(registros)
        print("Proveedor agregado.")


class ProductosCRUD(BaseCRUD):
    def __init__(self):
        super().__init__("productos.txt")

    def agregar(self):
        prod_id = input("ID producto: ")
        registros = self.leer_todos()
        if any(r[0] == prod_id for r in registros):
            print(" Producto ya existe.")
            return

        nombre = input("Nombre: ")
        stock = input("Stock inicial: ")
        precio = input("Precio: ")
        registros.append([prod_id, nombre, stock, precio])
        self.escribir_todos(registros)
        print("Producto agregado.")

    def modificar_stock(self, prod_id, cantidad):
        registros = self.leer_todos()
        for r in registros:
            if r[0] == prod_id:
                r[2] = str(int(r[2]) + cantidad)
                self.escribir_todos(registros)
                return True
        return False


class Compras:
    def __init__(self):
        self.proveedores = ProveedoresCRUD()
        self.productos = ProductosCRUD()
        self.archivo = "compras.txt"

    def registrar(self):
        nit = input("NIT proveedor: ")
        if not any(r[0] == nit for r in self.proveedores.leer_todos()):
            print(" Proveedor no encontrado.")
            return

        prod_id = input("ID producto: ")
        cantidad = int(input("Cantidad: "))
        if self.productos.modificar_stock(prod_id, cantidad):
            with open(self.archivo, "a") as f:
                f.write(f"{datetime.now().strftime('%Y%m%d%H%M%S')},{nit},{prod_id},{cantidad}\n")
            print("Compra registrada y stock actualizado.")
        else:
            print(" Producto no encontrado.")


class Ventas:
    def __init__(self):
        self.clientes = ClientesCRUD()
        self.productos = ProductosCRUD()
        self.archivo = "ventas.txt"

    def registrar(self):
        nit = input("NIT cliente: ")
        if not self.clientes.buscar_por_nit(nit):
            op = input("Cliente no encontrado. ¿Desea agregarlo? (s/n): ")
            if op.lower() == "s":
                self.clientes.agregar()
            else:
                return

        prod_id = input("ID producto: ")
        cantidad = int(input("Cantidad: "))
        registros = self.productos.leer_todos()
        for r in registros:
            if r[0] == prod_id:
                if int(r[2]) < cantidad:
                    print(" Stock insuficiente.")
                    return
                r[2] = str(int(r[2]) - cantidad)
                self.productos.escribir_todos(registros)
                with open(self.archivo, "a") as f:
                    f.write(f"{datetime.now().strftime('%Y%m%d%H%M%S')},{nit},{prod_id},{cantidad}\n")
                print(" Venta registrada y stock actualizado.")
                return
        print("Producto no encontrado.")


def menu_admin():
    clientes = ClientesCRUD()
    empleados = EmpleadosCRUD()
    proveedores = ProveedoresCRUD()
    productos = ProductosCRUD()
    compras = Compras()
    ventas = Ventas()

    while True:
        print("\n--- MENÚ ADMIN ---")
        print("1. CRUD Clientes")
        print("2. CRUD Empleados")
        print("3. CRUD Proveedores")
        print("4. CRUD Productos")
        print("5. Registrar Compra")
        print("6. Registrar Venta")
        print("0. Salir")
        op = input("Opción: ")

        if op == "1": clientes.agregar() or clientes.listar()
        elif op == "2": empleados.agregar() or empleados.listar()
        elif op == "3": proveedores.agregar() or proveedores.listar()
        elif op == "4": productos.agregar() or productos.listar()
        elif op == "5": compras.registrar()
        elif op == "6": ventas.registrar()
        elif op == "0": break


def menu_compras():
    proveedores = ProveedoresCRUD()
    productos = ProductosCRUD()
    compras = Compras()

    while True:
        print("\n--- MENÚ COMPRAS ---")
        print("1. CRUD Proveedores")
        print("2. CRUD Productos")
        print("3. Registrar Compra")
        print("0. Salir")
        op = input("Opción: ")

        if op == "1": proveedores.agregar() or proveedores.listar()
        elif op == "2": productos.agregar() or productos.listar()
        elif op == "3": compras.registrar()
        elif op == "0": break


def menu_ventas():
    clientes = ClientesCRUD()
    ventas = Ventas()

    while True:
        print("\n--- MENÚ VENTAS ---")
        print("1. CRUD Clientes")
        print("2. Registrar Venta")
        print("0. Salir")
        op = input("Opción: ")

        if op == "1": clientes.agregar() or clientes.listar()
        elif op == "2": ventas.registrar()
        elif op == "0": break


def login():
    print("=== LOGIN ===")
    usuario = input("Usuario: ")
    clave = input("Contraseña: ")

    if usuario == "admin" and clave == "123": menu_admin()
    elif usuario == "compras" and clave == "123": menu_compras()
    elif usuario == "ventas" and clave == "123": menu_ventas()
    else: print("Credenciales incorrectas.")


if __name__ == "__main__":
    login()
