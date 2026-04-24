class Prenda:
    def __init__(self, nombre, talla, marca, precio, estado):
        self.nombre = nombre
        self.talla = talla
        self.marca = marca
        self.precio = precio
        self.estado = estado
        self.vendida = False

    def mostrar(self):
        estado_venta = "Vendida" if self.vendida else "Disponible"
        print(f"{self.nombre} | Talla: {self.talla} | Marca: {self.marca} | "
              f"Precio: ${self.precio} | Estado: {self.estado} | {estado_venta}")


class UrbanCloset:
    def __init__(self):
        self.productos = []

    def agregar_prenda(self, prenda):
        self.productos.append(prenda)
        print("Prenda agregada correctamente.")

    def mostrar_productos(self):
        print("\n--- PRODUCTOS DISPONIBLES ---")
        for i, prenda in enumerate(self.productos, 1):
            if not prenda.vendida:
                print(f"{i}. ", end="")
                prenda.mostrar()

    def comprar_prenda(self, indice):
        if 0 <= indice < len(self.productos):
            prenda = self.productos[indice]
            if not prenda.vendida:
                prenda.vendida = True
                print(f"Compraste: {prenda.nombre} por ${prenda.precio}")
            else:
                print("Esa prenda ya fue vendida.")
        else:
            print("Índice no válido.")


# Ejemplo de uso
tienda = UrbanCloset()

tienda.agregar_prenda(Prenda("Chaqueta denim", "M", "Zara", 25, "Usado en buen estado"))
tienda.agregar_prenda(Prenda("Vestido floral", "S", "H&M", 18, "Como nuevo"))
tienda.agregar_prenda(Prenda("Pantalón cargo", "L", "Levi's", 30, "Usado"))

tienda.mostrar_productos()

tienda.comprar_prenda(0)

tienda.mostrar_productos()