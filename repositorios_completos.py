
ARCHIVO_CLIENTES = "clientes.txt"
ARCHIVO_PROVEEDORES = "proveedores.txt"
ARCHIVO_EMPLEADOS = "empleados.txt"
ARCHIVO_PRODUCTOS = "productos.txt"


class RepositorioBase:
    def __init__(self, archivo):
        self.archivo = archivo

    def _guardar_linea(self, linea):
        with open(self.archivo, "a") as f:
            f.write(linea + "\n")

    def _leer_lineas(self):
        try:
            with open(self.archivo, "r") as f:
                return [linea.strip() for linea in f]
        except FileNotFoundError:
            return []

    def _sobrescribir_lineas(self, lineas):
        with open(self.archivo, "w") as f:
            for linea in lineas:
                f.write(linea + "\n")


class RepositorioClientes(RepositorioBase):
    def __init__(self):
        super().__init__(ARCHIVO_CLIENTES)

    def crear(self, nit, nombre, direccion, telefono, correo):
        clientes = self.listar()
        if any(c[0] == nit for c in clientes):
            print("Error: El NIT ya existe.")
            return False
        self._guardar_linea(f"{nit},{nombre},{direccion},{telefono},{correo}")
        print("Cliente agregado correctamente.")
        return True

    def listar(self):
        lineas = self._leer_lineas()
        return [linea.split(",") for linea in lineas]

    def actualizar(self, nit, nombre, direccion, telefono, correo):
        clientes = self.listar()
        actualizado = False
        nuevas_lineas = []
        for c in clientes:
            if c[0] == nit:
                nuevas_lineas.append(f"{nit},{nombre},{direccion},{telefono},{correo}")
                actualizado = True
            else:
                nuevas_lineas.append(",".join(c))
        self._sobrescribir_lineas(nuevas_lineas)
        if actualizado:
            print(" Cliente actualizado correctamente.")
        else:
            print("Cliente no encontrado.")
        return actualizado

    def eliminar(self, nit):
        clientes = self.listar()
        nuevas_lineas = [",".join(c) for c in clientes if c[0] != nit]
        eliminado = len(nuevas_lineas) != len(clientes)
        self._sobrescribir_lineas(nuevas_lineas)
        if eliminado:
            print(" Cliente eliminado correctamente.")
        else:
            print(" Cliente no encontrado.")
        return eliminado

    def menu(self):
        while True:
            print("\n--- CRUD Clientes ---")
            print("1. Crear Cliente")
            print("2. Listar Clientes")
            print("3. Actualizar Cliente")
            print("4. Eliminar Cliente")
            print("5. Volver al menú principal")
            opcion = input("Opción: ")
            if opcion == "1":
                nit = input("NIT: ")
                nombre = input("Nombre: ")
                direccion = input("Dirección: ")
                telefono = input("Teléfono: ")
                correo = input("Correo: ")
                self.crear(nit, nombre, direccion, telefono, correo)
            elif opcion == "2":
                clientes = self.listar()
                if clientes:
                    for c in clientes:
                        print(f"NIT: {c[0]}, Nombre: {c[1]}, Dirección: {c[2]}, Teléfono: {c[3]}, Correo: {c[4]}")
                else:
                    print(" No hay clientes registrados.")
            elif opcion == "3":
                nit = input("NIT del cliente a actualizar: ")
                nombre = input("Nuevo nombre: ")
                direccion = input("Nueva dirección: ")
                telefono = input("Nuevo teléfono: ")
                correo = input("Nuevo correo: ")
                self.actualizar(nit, nombre, direccion, telefono, correo)
            elif opcion == "4":
                nit = input("NIT del cliente a eliminar: ")
                self.eliminar(nit)
            elif opcion == "5":
                break
            else:
                print(" Opción inválida.")
            if opcion in ["1","3","4"]:
                resp = input("Volver al menú principal (M) o continuar en CRUD (C)? ").strip().upper()
                if resp == "M": break


class RepositorioProveedores(RepositorioBase):
    def __init__(self):
        super().__init__(ARCHIVO_PROVEEDORES)

    def crear(self, nit, nombre, direccion, telefono, correo):
        proveedores = self.listar()
        if any(p[0] == nit for p in proveedores):
            print("Error: El NIT ya existe.")
            return False
        self._guardar_linea(f"{nit},{nombre},{direccion},{telefono},{correo}")
        print(" Proveedor agregado correctamente.")
        return True

    def listar(self):
        lineas = self._leer_lineas()
        return [linea.split(",") for linea in lineas]

    def actualizar(self, nit, nombre, direccion, telefono, correo):
        proveedores = self.listar()
        actualizado = False
        nuevas_lineas = []
        for p in proveedores:
            if p[0] == nit:
                nuevas_lineas.append(f"{nit},{nombre},{direccion},{telefono},{correo}")
                actualizado = True
            else:
                nuevas_lineas.append(",".join(p))
        self._sobrescribir_lineas(nuevas_lineas)
        if actualizado:
            print("Proveedor actualizado correctamente.")
        else:
            print(" Proveedor no encontrado.")
        return actualizado

    def eliminar(self, nit):
        proveedores = self.listar()
        nuevas_lineas = [",".join(p) for p in proveedores if p[0] != nit]
        eliminado = len(nuevas_lineas) != len(proveedores)
        self._sobrescribir_lineas(nuevas_lineas)
        if eliminado:
            print("Proveedor eliminado correctamente.")
        else:
            print(" Proveedor no encontrado.")
        return eliminado

    def menu(self):
        while True:
            print("\n--- CRUD Proveedores ---")
            print("1. Crear Proveedor")
            print("2. Listar Proveedores")
            print("3. Actualizar Proveedor")
            print("4. Eliminar Proveedor")
            print("5. Volver al menú principal")
            opcion = input("Opción: ")
            if opcion == "1":
                nit = input("NIT: ")
                nombre = input("Nombre: ")
                direccion = input("Dirección: ")
                telefono = input("Teléfono: ")
                correo = input("Correo: ")
                self.crear(nit, nombre, direccion, telefono, correo)
            elif opcion == "2":
                proveedores = self.listar()
                if proveedores:
                    for p in proveedores:
                        print(f"NIT: {p[0]}, Nombre: {p[1]}, Dirección: {p[2]}, Teléfono: {p[3]}, Correo: {p[4]}")
                else:
                    print("No hay proveedores registrados.")
            elif opcion == "3":
                nit = input("NIT del proveedor a actualizar: ")
                nombre = input("Nuevo nombre: ")
                direccion = input("Nueva dirección: ")
                telefono = input("Nuevo teléfono: ")
                correo = input("Nuevo correo: ")
                self.actualizar(nit, nombre, direccion, telefono, correo)
            elif opcion == "4":
                nit = input("NIT del proveedor a eliminar: ")
                self.eliminar(nit)
            elif opcion == "5":
                break
            else:
                print(" Opción inválida.")
            if opcion in ["1","3","4"]:
                resp = input("Volver al menú principal (M) o continuar en CRUD (C)? ").strip().upper()
                if resp == "M": break


class RepositorioEmpleados(RepositorioBase):
    def __init__(self):
        super().__init__(ARCHIVO_EMPLEADOS)

    def crear(self, usuario, password, rol, nombre, correo):
        empleados = self.listar()
        if any(e[0] == usuario for e in empleados):
            print(" Error: El usuario ya existe.")
            return False
        self._guardar_linea(f"{usuario},{password},{rol},{nombre},{correo}")
        print("Empleado agregado correctamente.")
        return True

    def listar(self):
        lineas = self._leer_lineas()
        return [linea.split(",") for linea in lineas]

    def actualizar(self, usuario, password, rol, nombre, correo):
        empleados = self.listar()
        actualizado = False
        nuevas_lineas = []
        for e in empleados:
            if e[0] == usuario:
                nuevas_lineas.append(f"{usuario},{password},{rol},{nombre},{correo}")
                actualizado = True
            else:
                nuevas_lineas.append(",".join(e))
        self._sobrescribir_lineas(nuevas_lineas)
        if actualizado:
            print("Empleado actualizado correctamente.")
        else:
            print(" Empleado no encontrado.")
        return actualizado

    def eliminar(self, usuario):
        empleados = self.listar()
        nuevas_lineas = [",".join(e) for e in empleados if e[0] != usuario]
        eliminado = len(nuevas_lineas) != len(empleados)
        self._sobrescribir_lineas(nuevas_lineas)
        if eliminado:
            print("Empleado eliminado correctamente.")
        else:
            print(" Empleado no encontrado.")
        return eliminado

    def menu(self):
        while True:
            print("\n--- CRUD Empleados ---")
            print("1. Crear Empleado")
            print("2. Listar Empleados")
            print("3. Actualizar Empleado")
            print("4. Eliminar Empleado")
            print("5. Volver al menú principal")
            opcion = input("Opción: ")
            if opcion == "1":
                usuario = input("Usuario: ")
                password = input("Contraseña: ")
                rol = input("Rol (superadmin/compras/ventas): ")
                nombre = input("Nombre: ")
                correo = input("Correo: ")
                self.crear(usuario, password, rol, nombre, correo)
            elif opcion == "2":
                empleados = self.listar()
                if empleados:
                    for e in empleados:
                        print(f"Usuario: {e[0]}, Rol: {e[2]}, Nombre: {e[3]}, Correo: {e[4]}")
                else:
                    print("No hay empleados registrados.")
            elif opcion == "3":
                usuario = input("Usuario del empleado a actualizar: ")
                password = input("Nueva contraseña: ")
                rol = input("Nuevo rol: ")
                nombre = input("Nuevo nombre: ")
                correo = input("Nuevo correo: ")
                self.actualizar(usuario, password, rol, nombre, correo)
            elif opcion == "4":
                usuario = input("Usuario del empleado a eliminar: ")
                self.eliminar(usuario)
            elif opcion == "5":
                break
            else:
                print(" Opción inválida.")
            if opcion in ["1","3","4"]:
                resp = input("Volver al menú principal (M) o continuar en CRUD (C)? ").strip().upper()
                if resp == "M": break


class RepositorioProductos(RepositorioBase):
    def __init__(self):
        super().__init__(ARCHIVO_PRODUCTOS)

    def crear(self, codigo, nombre, precio, stock, categoria):
        productos = self.listar()
        if any(p[0] == codigo for p in productos):
            print("Error: El código ya existe.")
            return False
        self._guardar_linea(f"{codigo},{nombre},{precio},{stock},{categoria}")
        print(" Producto agregado correctamente.")
        return True

    def listar(self):
        lineas = self._leer_lineas()
        return [linea.split(",") for linea in lineas]

    def actualizar(self, codigo, nombre, precio, stock, categoria):
        productos = self.listar()
        actualizado = False
        nuevas_lineas = []
        for p in productos:
            if p[0] == codigo:
                nuevas_lineas.append(f"{codigo},{nombre},{precio},{stock},{categoria}")
                actualizado = True
            else:
                nuevas_lineas.append(",".join(p))
        self._sobrescribir_lineas(nuevas_lineas)
        if actualizado:
            print(" Producto actualizado correctamente.")
        else:
            print("Producto no encontrado.")
        return actualizado

    def eliminar(self, codigo):
        productos = self.listar()
        nuevas_lineas = [",".join(p) for p in productos if p[0] != codigo]
        eliminado = len(nuevas_lineas) != len(productos)
        self._sobrescribir_lineas(nuevas_lineas)
        if eliminado:
            print(" Producto eliminado correctamente.")
        else:
            print(" Producto no encontrado.")
        return eliminado

    def menu(self):
        while True:
            print("\n--- CRUD Productos ---")
            print("1. Crear Producto")
            print("2. Listar Productos")
            print("3. Actualizar Producto")
            print("4. Eliminar Producto")
            print("5. Volver al menú principal")
            opcion = input("Opción: ")
            if opcion == "1":
                codigo = input("Código: ")
                nombre = input("Nombre: ")
                precio = input("Precio: ")
                stock = input("Stock: ")
                categoria = input("Categoría: ")
                self.crear(codigo, nombre, precio, stock, categoria)
            elif opcion == "2":
                productos = self.listar()
                if productos:
                    for p in productos:
                        print(f"Código: {p[0]}, Nombre: {p[1]}, Precio: {p[2]}, Stock: {p[3]}, Categoría: {p[4]}")
                else:
                    print(" No hay productos registrados.")
            elif opcion == "3":
                codigo = input("Código del producto a actualizar: ")
                nombre = input("Nuevo nombre: ")
                precio = input("Nuevo precio: ")
                stock = input("Nuevo stock: ")
                categoria = input("Nueva categoría: ")
                self.actualizar(codigo, nombre, precio, stock, categoria)
            elif opcion == "4":
                codigo = input("Código del producto a eliminar: ")
                self.eliminar(codigo)
            elif opcion == "5":
                break
            else:
                print(" Opción inválida.")
            if opcion in ["1","3","4"]:
                resp = input("Volver al menú principal (M) o continuar en CRUD (C)? ").strip().upper()
                if resp == "M": break
