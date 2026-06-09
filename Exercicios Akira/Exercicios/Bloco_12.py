# Exercicio 98
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def exibir_dados(self):
        print(f"Nome: {self.nome}")
        print(f"Idade: {self.idade}")


def exercicio_98():
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    pessoa = Pessoa(nome, idade)
    pessoa.exibir_dados()


# Exercicio 99
class Retangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura

    def calcular_perimetro(self):
        return 2 * (self.base + self.altura)


def exercicio_99():
    base = float(input("Digite a base: "))
    altura = float(input("Digite a altura: "))

    retangulo = Retangulo(base, altura)
    print(f"Area: {retangulo.calcular_area()}")
    print(f"Perimetro: {retangulo.calcular_perimetro()}")


# Exercicio 100
class ContaBancaria:
    def __init__(self, saldo):
        self.saldo = saldo

    def depositar(self, valor):
        if valor > 0:
            self.saldo += valor
        else:
            print("Valor invalido.")

    def sacar(self, valor):
        if valor <= 0:
            print("Valor invalido.")
        elif valor <= self.saldo:
            self.saldo -= valor
        else:
            print("Saldo insuficiente.")

    def exibir_saldo(self):
        print(f"Saldo: {self.saldo}")


def exercicio_100():
    saldo = float(input("Digite o saldo inicial: "))
    conta = ContaBancaria(saldo)

    valor = float(input("Digite um valor para depositar: "))
    conta.depositar(valor)

    valor = float(input("Digite um valor para sacar: "))
    conta.sacar(valor)

    conta.exibir_saldo()


def main():
    exercicio_98()
    exercicio_99()
    exercicio_100()


if __name__ == "__main__":
    main()
