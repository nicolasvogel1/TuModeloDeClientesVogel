from clientes.cliente import Cliente
from clientes.gestor import GestorClientes


def main():
    gestor = GestorClientes()

    cliente1 = Cliente("Nicolas", "Vogel", "nico@email.com", 10000)
    cliente2 = Cliente("Ana", "Perez", "ana@email.com", 5000)

    gestor.agregar_cliente(cliente1)
    gestor.agregar_cliente(cliente2)

    gestor.mostrar_clientes()

    print(cliente1.realizar_compra(2000))
    print(cliente2.agregar_saldo(3000))


if __name__ == "__main__":
    main()
