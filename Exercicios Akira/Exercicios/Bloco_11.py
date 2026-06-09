# Exercicio 95
def fatorial_recursivo(numero):
    if numero == 0:
        return 1
    else:
        return numero * fatorial_recursivo(numero - 1)


def exercicio_95():
    numero = int(input("Digite um numero inteiro: "))

    if numero >= 0:
        print(f"Fatorial: {fatorial_recursivo(numero)}")
    else:
        print("Numero invalido.")


# Exercicio 96
def soma_naturais(numero):
    if numero == 0:
        return 0
    else:
        return numero + soma_naturais(numero - 1)


def exercicio_96():
    numero = int(input("Digite um numero inteiro: "))

    if numero >= 0:
        print(f"Soma: {soma_naturais(numero)}")
    else:
        print("Numero invalido.")


# Exercicio 97
def fibonacci(numero):
    if numero == 0:
        return 0
    elif numero == 1:
        return 1
    else:
        return fibonacci(numero - 1) + fibonacci(numero - 2)


def exercicio_97():
    numero = int(input("Digite um numero inteiro: "))

    if numero >= 0:
        print(f"Fibonacci: {fibonacci(numero)}")
        print("Essa solucao pode ser lenta para numeros grandes, porque repete muitos calculos.")
    else:
        print("Numero invalido.")


def main():
    exercicio_95()
    exercicio_96()
    exercicio_97()


if __name__ == "__main__":
    main()
