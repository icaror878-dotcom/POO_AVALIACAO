from datetime import datetime
class Historico():
    def __init__(self):
        self.__transacoes = []

    @property
    def transacoes(self):
            return self.__transacoes

    def adicionar_transacoes(self, operacao):
         self.__transacoes.append(
              f"[{datetime.now().strftime('%d/%m/%Y %H:%M:%S')}] {operacao}"
         )
         