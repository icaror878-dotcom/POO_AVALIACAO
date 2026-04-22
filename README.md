# Sistema de Caixa Eletrônico (ATM) - POO em Python

Este projeto consiste na simulação de um sistema de Caixa Eletrônico (ATM) desenvolvido como parte da Avaliação de Programação Orientada a Objetos (POO). O objetivo principal é aplicar os conceitos fundamentais do paradigma orientado a objetos utilizando a linguagem Python.

##  Funcionalidades

O sistema permite as seguintes operações:
- **Criar Conta:** Registro de clientes e abertura de contas (Corrente ou Poupança).
- **Depositar:** Adição de saldo às contas cadastradas.
- **Sacar:** Retirada de valores respeitando as regras específicas de cada tipo de conta.
- **Consultar Saldo:** Verificação do saldo atual em tempo real.
- **Histórico:** Listagem detalhada de todas as operações realizadas na conta.

##  Conceitos de POO Aplicados

O projeto implementa:

1. **Pacotes:** Organização modular do código em pastas como `banco`, `contas`, `clientes` e `operacoes`.
2. **Classes e Objetos:** Modelagem de entidades do mundo real (Conta, Cliente, Banco).
3. **Herança:** As classes `ContaCorrente` e `ContaPoupanca` herdam atributos e métodos da classe base `Conta`.
4. **Polimorfismo:** O método de saque possui comportamentos distintos; a Conta Corrente permite um limite extra, enquanto a Poupança restringe ao saldo disponível.
5. **Agregação:** A classe `Banco` agrega múltiplos objetos do tipo `Conta`.
6.  **Composição:** A classe `Conta` possui um `Historico`. O histórico é instanciado dentro da conta e não existe sem ela.
7. **Encapsulamento:** Uso de atributos privados/protegidos e métodos de acesso para garantir a segurança dos dados.

## Estrutura do Projeto

```text
├── banco/          # Gerenciamento do sistema bancário (Agregação)
├── clientes/       # Cadastro de dados dos usuários
├── contas/         # Lógica de contas e regras de negócio (Herança/Polimorfismo)
├── operacoes/      # Registro de histórico (Composição)
└── main.py         # Ponto de entrada do sistema e interface via terminal