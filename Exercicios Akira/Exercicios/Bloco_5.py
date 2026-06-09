# Exercicio 41
def exercicio_41():
    for numero in range(1, 11):
        print(numero)


# Exercicio 42
def exercicio_42():
    for numero in range(0, 101):
        if numero % 2 == 0:
            print(numero)


# Exercicio 43
def exercicio_43():
    n = int(input("Digite um numero inteiro: "))
    soma = 0

    for numero in range(1, n + 1):
        soma += numero

    print(f"Soma: {soma}")


# Exercicio 44
def exercicio_44():
    numero = int(input("Digite um numero inteiro: "))

    for i in range(1, 11):
        print(f"{numero} x {i} = {numero * i}")


# Exercicio 45
def exercicio_45():
    soma = 0

    for i in range(5):
        numero = int(input("Digite um numero inteiro: "))
        soma += numero

    print(f"Soma total: {soma}")


# Exercicio 46
def exercicio_46():
    positivos = 0
    negativos = 0
    zeros = 0

    for i in range(10):
        numero = float(input("Digite um numero: "))

        if numero > 0:
            positivos += 1
        elif numero < 0:
            negativos += 1
        else:
            zeros += 1

    print(f"Positivos: {positivos}")
    print(f"Negativos: {negativos}")
    print(f"Zeros: {zeros}")


# Exercicio 47
def exercicio_47():
    n = int(input("Digite um numero inteiro: "))
    fatorial = 1

    if n < 0:
        print("Nao existe fatorial de numero negativo.")
    else:
        for numero in range(1, n + 1):
            fatorial *= numero

        print(f"Fatorial: {fatorial}")


# Exercicio 48
def exercicio_48():
    primeiro = 0
    segundo = 1

    for i in range(15):
        print(primeiro)
        proximo = primeiro + segundo
        primeiro = segundo
        segundo = proximo


# Exercicio 49
def exercicio_49():
    soma = 0

    while True:
        numero = int(input("Digite um numero inteiro ou 0 para sair: "))

        if numero == 0:
            break

        soma += numero

    print(f"Soma: {soma}")


# Exercicio 50
def exercicio_50():
    while True:
        print("1 - Somar")
        print("2 - Subtrair")
        print("3 - Multiplicar")
        print("4 - Dividir")
        print("0 - Sair")

        opcao = input("Escolha uma opcao: ")

        if opcao == "0":
            break

        numero_1 = float(input("Digite o primeiro numero: "))
        numero_2 = float(input("Digite o segundo numero: "))

        if opcao == "1":
            print(f"Resultado: {numero_1 + numero_2}")
        elif opcao == "2":
            print(f"Resultado: {numero_1 - numero_2}")
        elif opcao == "3":
            print(f"Resultado: {numero_1 * numero_2}")
        elif opcao == "4":
            if numero_2 != 0:
                print(f"Resultado: {numero_1 / numero_2}")
            else:
                print("Nao e possivel dividir por zero.")
        else:
            print("Opcao invalida.")


def main():
    exercicio_41()
    exercicio_42()
    exercicio_43()
    exercicio_44()
    exercicio_45()
    exercicio_46()
    exercicio_47()
    exercicio_48()
    exercicio_49()
    exercicio_50()


if __name__ == "__main__":
    main()
