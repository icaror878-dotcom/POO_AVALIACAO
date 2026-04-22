from cliente.Cliente import Cliente
from contas.Contas import ContaCorrente, ContaPoupanca
from banco.Banco import Banco

def menu():
    print("\n=== CAIXA ELETRÔNICO ===")
    print("1 - Criar Conta")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Consultar Saldo")
    print("5 - Histórico")
    print("0 - Sair")
    return input("Escolha uma opção: ")

meu_banco = Banco("POO Banco")

while True:
    opcao = menu()

    if opcao == "1":
        nome = input("Nome do Cliente: ")
        cpf = input("CPF: ")
        num = input("Número da Conta: ")
        tipo = input("Tipo (1-Corrente, 2-Poupança): ")
        
        cliente = Cliente(nome, cpf)
        if tipo == "1":
            nova_conta = ContaCorrente(num, cliente)
        else:
            nova_conta = ContaPoupanca(num, cliente)
            
        meu_banco.adicionar_conta(nova_conta)
        print("Conta criada com sucesso!")

    elif opcao == "2":
        num = input("Número da conta: ")
        conta = meu_banco.buscar_conta(num)
        if conta:
            valor = float(input("Valor do depósito: "))
            if conta.depositar(valor):
                print("Depósito realizado!")
        else:
            print("Conta não encontrada.")

    elif opcao == "3":
        num = input("Número da conta: ")
        conta = meu_banco.buscar_conta(num)
        if conta:
            valor = float(input("Valor do saque: "))
            if conta.sacar(valor):
                print("Saque realizado!")
            else:
                print("Saldo insuficiente ou operação negada.")
        else:
            print("Conta não encontrada.")

    elif opcao == "4":
        num = input("Número da conta: ")
        conta = meu_banco.buscar_conta(num)
        if conta:
            print(f"Saldo atual: R$ {conta.saldo:.2f}") 
        
        else:
            print("Conta não encontrada.")

    elif opcao == "5":
        num = input("Número da conta: ")
        conta = meu_banco.buscar_conta(num)
        if conta:
            print("\n--- Histórico de Operações ---")
            for t in conta.exibir_historico():
                print(t)
        else:
            print("Conta não encontrada.")

    elif opcao == "0":
        print("Saindo...")
        break