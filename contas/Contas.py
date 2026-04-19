from operacoes.Historico import Historico
class Conta():
    def __init__(self, numero, cliente):
        self._saldo = 0.0
        self._numero = numero
        self._cliente = cliente
        self._historico = Historico()

    @property
    def saldo(self):
        return self._saldo

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            self._historico.adicionar_transacao(f"Depósito: R$ {valor:.2f}")
            return True
        return False

    def sacar(self, valor):
        pass

    def exibir_historico(self):
        return self._historico.transacoes

class ContaCorrente(Conta):
    def sacar(self, valor):
        limite = 500
        if valor <= (self._saldo + limite):
            self._saldo -= valor
            self._historico.adicionar_transacao(f"Saque (CC): R$ {valor:.2f}")
            return True
        return False

class ContaPoupanca(Conta):
    def sacar(self, valor):
        if valor <= self._saldo:
            self._saldo -= valor
            self._historico.adicionar_transacao(f"Saque (CP): R$ {valor:.2f}")
            return True
        return False