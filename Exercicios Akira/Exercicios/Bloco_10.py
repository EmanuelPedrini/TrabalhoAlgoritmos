# Exercicio 87
def maior_numero(a, b):
    if a > b:
        return a
    else:
        return b


def exercicio_87():
    a = float(input("Digite um numero: "))
    b = float(input("Digite outro numero: "))

    maior = maior_numero(a, b)
    print(f"Maior: {maior}")


# Exercicio 88
def eh_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False


def exercicio_88():
    numero = int(input("Digite um numero inteiro: "))
    print(eh_par(numero))


# Exercicio 89
def media_lista(lista):
    soma = 0

    for numero in lista:
        soma += numero

    if len(lista) > 0:
        return soma / len(lista)
    else:
        return 0


def exercicio_89():
    numeros = []
    quantidade = int(input("Digite a quantidade de numeros: "))

    for i in range(quantidade):
        numero = float(input("Digite um numero: "))
        numeros.append(numero)

    if quantidade > 0:
        media = media_lista(numeros)
        print(f"Media: {media}")
    else:
        print("Lista vazia.")


# Exercicio 90
def saudacao(nome):
    print(f"Ola, {nome}")


def exercicio_90():
    nome = input("Digite um nome: ")
    saudacao(nome)


# Exercicio 91
def fatorial(numero):
    resultado = 1

    for i in range(1, numero + 1):
        resultado *= i

    return resultado


def exercicio_91():
    numero = int(input("Digite um numero inteiro: "))

    if numero >= 0:
        print(f"Fatorial: {fatorial(numero)}")
    else:
        print("Numero invalido.")


# Exercicio 92
def soma_diagonal_principal(mtz):
    soma = 0

    for i in range(len(mtz)):
        soma += mtz[i][i]

    return soma


def exercicio_92():
    mtz = []
    col = 3
    lin = 3

    for c in range(col):
        linn = []
        for l in range(lin):
            number = float(input("Digite um numero: "))
            linn.append(number)
        mtz.append(linn)

    for ln in mtz:
        print(ln)

    print(f"Soma da diagonal principal: {soma_diagonal_principal(mtz)}")


# Exercicio 93
def contar_vogais(texto):
    quantidade = 0

    for letra in texto:
        if letra in "aeiouAEIOU":
            quantidade += 1

    return quantidade


def exercicio_93():
    texto = input("Digite um texto: ")
    print(f"Quantidade de vogais: {contar_vogais(texto)}")


# Exercicio 94
def exibir_lista(lista):
    for i in range(len(lista)):
        print(f"{i}: {lista[i]}")


def exercicio_94():
    lista = []
    quantidade = int(input("Digite a quantidade de itens: "))

    for i in range(quantidade):
        item = input("Digite um item: ")
        lista.append(item)

    exibir_lista(lista)


def main():
    exercicio_87()
    exercicio_88()
    exercicio_89()
    exercicio_90()
    exercicio_91()
    exercicio_92()
    exercicio_93()
    exercicio_94()


if __name__ == "__main__":
    main()
