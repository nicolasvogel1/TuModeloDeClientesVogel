from .cliente import Cliente


class GestorClientes:
    def __init__(self):
        self.lista_clientes = []

    def agregar_cliente(self, cliente):
        if isinstance(cliente, Cliente):
            self.lista_clientes.append(cliente)

    def mostrar_clientes(self):
        for cliente in self.lista_clientes:
            print(cliente)


def guardar_clientes(self, archivo="clientes.txt"):
    with open(archivo, "w", encoding="utf-8") as f:
        for cliente in self.lista_clientes:
            f.write(str(cliente) + "\n")
