class Banco:
    def __init__(self, nome):
        self.nome = nome
        self.contas = [] 

    def adicionar_conta(self, conta):
        self.contas.append(conta)

    def buscar_conta(self, numero):
        for conta in self.contas:
            if conta._numero == numero:
                return conta
        return None