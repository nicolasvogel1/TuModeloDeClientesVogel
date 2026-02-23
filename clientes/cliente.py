class Cliente:
    total_clientes = 0  # atributo de clase

    def __init__(self, nombre, apellido, email, saldo=0):
        self.nombre = nombre
        self.apellido = apellido
        self.email = email
        self.saldo = saldo
        Cliente.total_clientes += 1

    def __str__(self):
        return f"Cliente: {self.nombre} {self.apellido} | Email: {self.email} | Saldo: ${self.saldo}"

    # Método 1
    def agregar_saldo(self, monto):
        if monto > 0:
            self.saldo += monto
            return f"Saldo actualizado: ${self.saldo}"
        return "El monto debe ser positivo"

    # Método 2
    def realizar_compra(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            return f"Compra realizada. Saldo restante: ${self.saldo}"
        return "Saldo insuficiente"


class ClientePremium(Cliente):
    def __init__(self, nombre, apellido, email, saldo=0, descuento=0.1):
        super().__init__(nombre, apellido, email, saldo)
        self.descuento = descuento

    def realizar_compra(self, monto):
        monto_con_descuento = monto * (1 - self.descuento)
        return super().realizar_compra(monto_con_descuento)
