# Exercicio 31
def exercicio_31():
    numero = int(input("Digite um numero inteiro: "))

    if numero > 0:
        print("Positivo")
    elif numero < 0:
        print("Negativo")
    else:
        print("Zero")


# Exercicio 32
def exercicio_32():
    numero = int(input("Digite um numero inteiro: "))

    if numero % 2 == 0:
        print("Par")
    else:
        print("Impar")


# Exercicio 33
def exercicio_33():
    numero_1 = float(input("Digite o primeiro numero: "))
    numero_2 = float(input("Digite o segundo numero: "))

    if numero_1 > numero_2:
        print("O primeiro numero e maior.")
    elif numero_2 > numero_1:
        print("O segundo numero e maior.")
    else:
        print("Os numeros sao iguais.")


# Exercicio 34
def exercicio_34():
    media = float(input("Digite a media final: "))

    if media >= 7:
        print("Aprovado")
    elif media >= 5:
        print("Recuperacao")
    else:
        print("Reprovado")


# Exercicio 35
def exercicio_35():
    ano = int(input("Digite um ano: "))

    if (ano % 400 == 0) or (ano % 4 == 0 and ano % 100 != 0):
        print("Ano bissexto")
    else:
        print("Ano nao bissexto")


# Exercicio 36
def exercicio_36():
    lado_1 = float(input("Digite o primeiro lado: "))
    lado_2 = float(input("Digite o segundo lado: "))
    lado_3 = float(input("Digite o terceiro lado: "))

    forma_triangulo = lado_1 + lado_2 > lado_3 and lado_1 + lado_3 > lado_2 and lado_2 + lado_3 > lado_1

    if forma_triangulo:
        if lado_1 == lado_2 and lado_2 == lado_3:
            print("Triangulo equilatero")
        elif lado_1 == lado_2 or lado_1 == lado_3 or lado_2 == lado_3:
            print("Triangulo isosceles")
        else:
            print("Triangulo escaleno")
    else:
        print("Nao forma triangulo")


# Exercicio 37
def exercicio_37():
    preco = float(input("Digite o preco do produto: "))

    print("1 - A vista com 10% de desconto")
    print("2 - Em 2 vezes sem juros")
    print("3 - Em 3 vezes com 10% de acrescimo")
    opcao = int(input("Digite a forma de pagamento: "))

    if opcao == 1:
        print(f"Valor final: {preco * 0.90:.2f}")
    elif opcao == 2:
        print(f"Valor final: {preco:.2f}")
        print(f"Parcela: {preco / 2:.2f}")
    elif opcao == 3:
        valor_final = preco * 1.10
        print(f"Valor final: {valor_final:.2f}")
        print(f"Parcela: {valor_final / 3:.2f}")
    else:
        print("Opcao invalida")


# Exercicio 38
def exercicio_38():
    peso = float(input("Digite seu peso: "))
    altura = float(input("Digite sua altura: "))

    if altura > 0:
        imc = peso / (altura ** 2)
        print(f"IMC: {imc:.2f}")

        if imc < 18.5:
            print("Abaixo do peso")
        elif imc < 25:
            print("Peso normal")
        elif imc < 30:
            print("Sobrepeso")
        else:
            print("Obesidade")
    else:
        print("Altura invalida")


# Exercicio 39
def exercicio_39():
    idade = int(input("Digite a idade: "))

    if idade < 0:
        print("Idade invalida")
    elif idade <= 12:
        print("Crianca")
    elif idade <= 17:
        print("Adolescente")
    elif idade <= 59:
        print("Adulto")
    else:
        print("Idoso")


# Exercicio 40
def exercicio_40():
    nota_1 = float(input("Digite a primeira nota: "))
    nota_2 = float(input("Digite a segunda nota: "))
    frequencia = float(input("Digite a frequencia: "))

    media = (nota_1 + nota_2) / 2
    nota_ok = media >= 7
    frequencia_ok = frequencia >= 75

    if nota_ok and frequencia_ok:
        print("Aprovado")
    elif not nota_ok and not frequencia_ok:
        print("Reprovado por nota e frequencia")
    elif not nota_ok:
        print("Reprovado por nota")
    else:
        print("Reprovado por frequencia")


def main():
    exercicio_31()
    exercicio_32()
    exercicio_33()
    exercicio_34()
    exercicio_35()
    exercicio_36()
    exercicio_37()
    exercicio_38()
    exercicio_39()
    exercicio_40()


if __name__ == "__main__":
    main()
