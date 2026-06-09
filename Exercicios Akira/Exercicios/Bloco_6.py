# Exercicio 51
def exercicio_51():
    soma = 0
    quantidade = 0

    while True:
        idade = int(input("Digite uma idade ou uma idade negativa para sair: "))

        if idade < 0:
            break

        soma += idade
        quantidade += 1

    if quantidade > 0:
        print(f"Media: {soma / quantidade:.2f}")
    else:
        print("Nenhuma idade valida foi digitada.")


# Exercicio 52
def exercicio_52():
    maior = 0
    menor = 0

    for i in range(10):
        numero = int(input("Digite um numero inteiro: "))

        if i == 0:
            maior = numero
            menor = numero
        else:
            if numero > maior:
                maior = numero
            if numero < menor:
                menor = numero

    print(f"Maior: {maior}")
    print(f"Menor: {menor}")


# Exercicio 53
def exercicio_53():
    n = int(input("Digite um numero inteiro: "))
    primo = True

    if n < 2:
        primo = False
    else:
        for divisor in range(2, n):
            if n % divisor == 0:
                primo = False

    if primo:
        print("E primo")
    else:
        print("Nao e primo")


# Exercicio 54
def exercicio_54():
    for numero in range(1, 101):
        primo = True

        if numero < 2:
            primo = False
        else:
            for divisor in range(2, numero):
                if numero % divisor == 0:
                    primo = False

        if primo:
            print(numero)


# Exercicio 55
def exercicio_55():
    numero = int(input("Digite um numero inteiro positivo: "))
    soma = 0

    if numero > 0:
        for divisor in range(1, numero + 1):
            if numero % divisor == 0:
                soma += divisor

        print(f"Soma dos divisores: {soma}")
    else:
        print("Numero invalido.")


# Exercicio 56
def exercicio_56():
    numero = int(input("Digite um numero inteiro: "))
    sinal = 1
    invertido = 0

    if numero < 0:
        sinal = -1
        numero = numero * -1

    while numero > 0:
        digito = numero % 10
        invertido = invertido * 10 + digito
        numero = numero // 10

    print(f"Numero invertido: {invertido * sinal}")


# Exercicio 57
def exercicio_57():
    senha_cadastrada = input("Cadastre uma senha: ")
    acertou = False

    for tentativa in range(3):
        senha = input("Digite a senha: ")

        if senha == senha_cadastrada:
            acertou = True
            break
        else:
            print("Senha incorreta.")

    if acertou:
        print("Login realizado.")
    else:
        print("Tentativas encerradas.")


# Exercicio 58
def exercicio_58():
    soma = 0
    quantidade = 0

    while True:
        numero = int(input("Digite um numero inteiro: "))

        if numero % 2 == 0:
            soma += numero
            quantidade += 1

        continuar = input("Deseja continuar? s/n: ")

        if continuar == "n":
            break

    if quantidade > 0:
        print(f"Media dos pares: {soma / quantidade:.2f}")
    else:
        print("Nenhum numero par foi digitado.")


# Exercicio 59
def exercicio_59():
    numero = int(input("Digite um numero inteiro: "))
    soma = 0

    for divisor in range(1, numero):
        if numero % divisor == 0:
            soma += divisor

    if numero > 0 and soma == numero:
        print("E perfeito")
    else:
        print("Nao e perfeito")


# Exercicio 60
def exercicio_60():
    numero = int(input("Digite um numero inteiro: "))
    binario = ""

    if numero == 0:
        binario = "0"
    else:
        while numero > 0:
            resto = numero % 2
            binario = str(resto) + binario
            numero = numero // 2

    print(f"Binario: {binario}")


def main():
    exercicio_51()
    exercicio_52()
    exercicio_53()
    exercicio_54()
    exercicio_55()
    exercicio_56()
    exercicio_57()
    exercicio_58()
    exercicio_59()
    exercicio_60()


if __name__ == "__main__":
    main()
