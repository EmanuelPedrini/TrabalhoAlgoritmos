# Exercicio 71
def exercicio_71():
    numbers = []

    quantity = int(input("Digite a quantidade de numeros: "))

    for i in range(quantity):
        number = float(input("Digite um numero: "))
        numbers.append(number)

    if len(numbers) > 0:
        rotated = [numbers[-1]] + numbers[:-1]
        ## Pega o ultimo
        ## Faz uma nova lista com o ultimo + lista original sem o ultimo
        ## Indices negativos em python contam de tras para frente
        print(rotated)
    else:
        print("Lista vazia.")

# Exercicio 72
def exercicio_72():
    numbers = []

    quantity = int(input("Digite a quantidade de numeros: "))

    for i in range(quantity):
        number = float(input("Digite um numero: "))
        numbers.append(number)

    if len(numbers) > 0:
        Order = True
        for i in range(len(numbers) - 1):
            if numbers[i] > numbers[i + 1]:
                Order = False

        if Order:
            print("A lista esta em ordem crescente.")
        else:
            print("A lista nao esta em ordem crescente.")
    else:
        print("Lista vazia.")

# Exercicio 73
def exercicio_73():
    numbers = []

    quantity = int(input("Digite a quantidade de numeros: "))

    for i in range(quantity):
        number = float(input("Digite um numero: "))
        numbers.append(number)

    if len(numbers) > 0:
        distintos = []

        for number in numbers:
            if number not in distintos:
                distintos.append(number)

        if len(distintos) >= 2:
            sortd = sorted(distintos)
            print(f"O segundo maior e: {sortd[-2]}")
        else:
            print("Nao existe segundo maior valor distinto.")

    else:
        print("Lista vazia.")


# Exercicio 74
def exercicio_74():
    numbers = []

    quantity = int(input("Digite a quantidade de numeros: "))

    for i in range(quantity):
        number = float(input("Digite um numero: "))
        numbers.append(number)

    if len(numbers) > 0:
        Positives = []
        Negatives = []
        for i in numbers:
            if i < 0:
                Negatives.append(i)
            elif i > 0:
                Positives.append(i)
        print(f"Positivos: {Positives}, Negativos: {Negatives}")
    else:
        print("Lista vazia.")


# Exercicio 75
def exercicio_75():
    numbers = []

    quantity = int(input("Digite a quantidade de numeros: "))

    for i in range(quantity):
        number = float(input("Digite um numero: "))
        numbers.append(number)

    if len(numbers) > 0:
        Wanted = int(input("Qual numero voce quer?"))
        Ta = -1
        for i in range(len(numbers)):
            if numbers[i] == Wanted:
                if Ta == -1:
                    Ta = i
        print(f"Posicao: {Ta}")
    else:
        print("Lista vazia.")


# Exercicio 76
def exercicio_76():
    numbers = []
    numbers2 = []
    quantity = int(input("Digite a quantidade de numeros: "))
    for i in range(quantity):
        number = float(input("Digite um numero: "))
        numbers.append(number)

    quantity = int(input("Digite a quantidade de numeros: "))
    for i in range(quantity):
        number = float(input("Digite um numero: "))
        numbers2.append(number)
    numbers3 = []
    for i in numbers:
        if i in numbers2 and i not in numbers3:
            numbers3.append(i)
    print(numbers3)


# Exercicio 77
def exercicio_77():
    numbers = []
    dict_num = {}
    quantity = int(input("Digite a quantidade de numeros: "))

    for i in range(quantity):
        number = float(input("Digite um numero: "))
        numbers.append(number)

    if len(numbers) > 0:
        for i in numbers:
            dict_num[str(i)] = 0
        for n in numbers:
            dict_num[str(n)] += 1
        print(dict_num)
    else:
        print("Lista vazia.")


# Exercicio 78
def exercicio_78():
    numbers = []
    numbers2 = []
    tt = 0
    quantity = int(input("Digite a quantidade de numeros: "))
    for i in range(quantity):
        number = float(input("Digite um numero: "))
        numbers.append(number)

    for i in numbers:
        tt += i
        numbers2.append(tt)
    print(numbers2)


def main():
    exercicio_71()
    exercicio_72()
    exercicio_73()
    exercicio_74()
    exercicio_75()
    exercicio_76()
    exercicio_77()
    exercicio_78()


if __name__ == "__main__":
    main()
