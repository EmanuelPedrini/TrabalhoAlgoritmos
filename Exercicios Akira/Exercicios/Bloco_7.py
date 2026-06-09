# Exercicio 61
def exercicio_61():
    numeros = []

    for i in range(5):
        numero = int(input("Digite um numero inteiro: "))
        numeros.append(numero)

    print(numeros)


# Exercicio 62
def exercicio_62():
    numeros = []
    soma = 0

    for i in range(10):
        numero = float(input("Digite um numero: "))
        numeros.append(numero)
        soma += numero

    print(f"Soma: {soma}")
    print(f"Media: {soma / len(numeros):.2f}")


# Exercicio 63
def exercicio_63():
    numeros = []

    for i in range(8):
        numero = float(input("Digite um numero: "))
        numeros.append(numero)

    maior = numeros[0]
    posicao = 0

    for i in range(len(numeros)):
        if numeros[i] > maior:
            maior = numeros[i]
            posicao = i

    print(f"Maior valor: {maior}")
    print(f"Posicao: {posicao}")


# Exercicio 64
def exercicio_64():
    numeros = []
    pares = []

    for i in range(10):
        numero = int(input("Digite um numero inteiro: "))
        numeros.append(numero)

        if numero % 2 == 0:
            pares.append(numero)

    print(f"Lista original: {numeros}")
    print(f"Pares: {pares}")


# Exercicio 65
def exercicio_65():
    nomes = []

    for i in range(6):
        nome = input("Digite um nome: ")
        nomes.append(nome)

    nomes.sort()
    print(nomes)


# Exercicio 66
def exercicio_66():
    numeros = []
    contador = 0

    for i in range(10):
        numero = int(input("Digite um numero inteiro: "))
        numeros.append(numero)

    alvo = int(input("Digite o valor que deseja procurar: "))

    for numero in numeros:
        if numero == alvo:
            contador += 1

    print(f"O valor apareceu {contador} vezes.")


# Exercicio 67
def exercicio_67():
    numeros = []
    quadrados = []

    for i in range(7):
        numero = float(input("Digite um numero: "))
        numeros.append(numero)
        quadrados.append(numero ** 2)

    print(f"Numeros: {numeros}")
    print(f"Quadrados: {quadrados}")


# Exercicio 68
def exercicio_68():
    lista_1 = []
    lista_2 = []
    soma = []

    print("Primeira lista")
    for i in range(5):
        numero = float(input("Digite um numero: "))
        lista_1.append(numero)

    print("Segunda lista")
    for i in range(5):
        numero = float(input("Digite um numero: "))
        lista_2.append(numero)

    for i in range(5):
        soma.append(lista_1[i] + lista_2[i])

    print(f"Lista soma: {soma}")


# Exercicio 69
def exercicio_69():
    numeros = []
    sem_repetidos = []

    for i in range(10):
        numero = int(input("Digite um numero inteiro: "))
        numeros.append(numero)

    for numero in numeros:
        if numero not in sem_repetidos:
            sem_repetidos.append(numero)

    print(f"Lista original: {numeros}")
    print(f"Sem repetidos: {sem_repetidos}")


# Exercicio 70
def exercicio_70():
    notas = []
    soma = 0
    acima_media = 0
    quantidade = int(input("Digite a quantidade de alunos: "))

    for i in range(quantidade):
        nota = float(input("Digite a nota do aluno: "))
        notas.append(nota)
        soma += nota

    media = soma / quantidade

    for nota in notas:
        if nota > media:
            acima_media += 1

    print(f"Media da turma: {media:.2f}")
    print(f"Alunos acima da media: {acima_media}")


def main():
    exercicio_61()
    exercicio_62()
    exercicio_63()
    exercicio_64()
    exercicio_65()
    exercicio_66()
    exercicio_67()
    exercicio_68()
    exercicio_69()
    exercicio_70()


if __name__ == "__main__":
    main()
