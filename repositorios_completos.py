# repositorios_completos.py
from datetime import datetime
import os


FILES = {
    "categorias": "categorias.txt",
    "productos": "productos.txt",
    "clientes": "clientes.txt",
    "empleados": "empleados.txt",
    "proveedores": "proveedores.txt",
    "compras": "compras.txt",
    "detalle_compras": "detalle_compras.txt",
    "ventas": "ventas.txt",
    "detalle_ventas": "detalle_ventas.txt"
}

SEP = ":"

class BaseRepository:
    def __init__(self, filename, fields, id_field):
        self.filename = filename
        self.fields = fields
        self.id_field = id_field

        if not os.path.exists(self.filename):
            open(self.filename, "a").close()

    def _parse_line(self, line):
        parts = line.strip().split(SEP)
        while len(parts) < len(self.fields):
            parts.append("")
        return dict(zip(self.fields, parts))

    def _line_from_item(self, item):
        return SEP.join(str(item.get(f, "")) for f in self.fields)

    def read_all(self):
        items = []
        with open(self.filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                items.append(self._parse_line(line))
        return items

    def save_all(self, items):
        with open(self.filename, "w", encoding="utf-8") as f:
            for item in items:
                f.write(self._line_from_item(item) + "\n")

    def list(self):
        return self.read_all()

    def get(self, key):
        for it in self.read_all():
            if it[self.id_field] == str(key):
                return it
        return None

    def exists(self, key):
        return self.get(key) is not None

    def add(self, item):
        if self.exists(item[self.id_field]):
            return False, "Ya existe"
        items = self.read_all()
        items.append(item)
        self.save_all(items)
        return True, "Agregado"

    def update(self, key, new_item):
        items = self.read_all()
        updated = False
        for i, it in enumerate(items):
            if it[self.id_field] == str(key):
                items[i] = new_item
                updated = True
        if updated:
            self.save_all(items)
            return True, "Actualizado"
        else:
            return False, "No encontrado"

    def delete(self, key):
        items = self.read_all()
        new = [it for it in items if it[self.id_field] != str(key)]
        if len(new) == len(items):
            return False, "No encontrado"
        self.save_all(new)
        return True, "Eliminado"


class CategoriaRepo(BaseRepository):
    def __init__(self):
        super().__init__(FILES["categorias"], ["IDCategoria", "Nombre"], "IDCategoria")

    def add(self, item):

        if not item.get("IDCategoria"):
            item["IDCategoria"] = str(len(self.read_all()) + 1)
        for c in self.read_all():
            if c["Nombre"].lower() == item["Nombre"].lower():
                return False, "Nombre de categoría ya existe"
        return super().add(item)


class ProductoRepo(BaseRepository):
    def __init__(self):
        super().__init__(FILES["productos"], ["IDProducto", "Nombre", "IDCategoria", "Precio", "Stock"], "IDProducto")

    def add(self, item):
        cat_repo = CategoriaRepo()
        if not cat_repo.exists(item["IDCategoria"]):
            return False, "Categoría no existe"
        if not item.get("IDProducto"):
            item["IDProducto"] = str(len(self.read_all()) + 1)
        item["Stock"] = str(int(item.get("Stock", 0)))
        item["Precio"] = str(item.get("Precio", "0"))
        return super().add(item)

    def change_stock(self, id_producto, delta):
        productos = self.read_all()
        for p in productos:
            if p["IDProducto"] == str(id_producto):
                p["Stock"] = str(int(p.get("Stock", 0)) + int(delta))
                self.save_all(productos)
                return True
        return False


class ClienteRepo(BaseRepository):
    def __init__(self):
        super().__init__(FILES["clientes"], ["NIT", "Nombre", "Direccion", "Telefono", "Correo"], "NIT")

    def add(self, item):
        # NIT obligatorio
        if not item.get("NIT"):
            return False, "NIT requerido"
        return super().add(item)


class EmpleadoRepo(BaseRepository):
    def __init__(self):
        super().__init__(FILES["empleados"], ["Usuario", "Password", "Rol", "Nombre", "Correo"], "Usuario")

    def add(self, item):
        if not item.get("Usuario"):
            return False, "Usuario requerido"
        return super().add(item)


class ProveedorRepo(BaseRepository):
    def __init__(self):
        super().__init__(FILES["proveedores"], ["NIT", "Nombre", "Direccion", "Telefono", "Correo"], "NIT")

    def add(self, item):
        if not item.get("NIT"):
            return False, "NIT requerido"
        return super().add(item)


class CompraRepo(BaseRepository):
    def __init__(self):
        super().__init__(FILES["compras"], ["IDCompra", "FechaIngreso", "IDEmpleado", "NIT", "Total"], "IDCompra")

    def add(self, item):
        if not item.get("IDCompra"):
            item["IDCompra"] = str(len(self.read_all()) + 1)
        return super().add(item)


class DetalleCompraRepo(BaseRepository):
    def __init__(self):
        super().__init__(FILES["detalle_compras"], ["IDDetalleCompra", "IDCompra", "IDProducto", "Cantidad", "Subtotal", "FechaCaducidad"], "IDDetalleCompra")

    def add(self, item):
        if not item.get("IDDetalleCompra"):
            item["IDDetalleCompra"] = str(len(self.read_all()) + 1)
        return super().add(item)


class VentaRepo(BaseRepository):
    def __init__(self):
        super().__init__(FILES["ventas"], ["IDVenta", "Fecha", "IDEmpleado", "NIT", "Total"], "IDVenta")

    def add(self, item):
        if not item.get("IDVenta"):
            item["IDVenta"] = str(len(self.read_all()) + 1)
        return super().add(item)


class DetalleVentaRepo(BaseRepository):
    def __init__(self):
        super().__init__(FILES["detalle_ventas"], ["IDDetalleVenta", "IDVenta", "IDProducto", "Cantidad", "Subtotal"], "IDDetalleVenta")

    def add(self, item):
        if not item.get("IDDetalleVenta"):
            item["IDDetalleVenta"] = str(len(self.read_all()) + 1)
        return super().add(item)

class Repositorios:
    def __init__(self):
        self.categorias = CategoriaRepo()
        self.productos = ProductoRepo()
        self.clientes = ClienteRepo()
        self.empleados = EmpleadoRepo()
        self.proveedores = ProveedorRepo()
        self.compras = CompraRepo()
        self.detalle_compras = DetalleCompraRepo()
        self.ventas = VentaRepo()
        self.detalle_ventas = DetalleVentaRepo()
