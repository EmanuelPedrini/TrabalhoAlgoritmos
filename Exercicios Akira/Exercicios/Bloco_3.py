# Exercicio 21
def exercicio_21():
    numero_1 = float(input("Digite o primeiro numero: "))
    numero_2 = float(input("Digite o segundo numero: "))

    print(f"Igual: {numero_1 == numero_2}")
    print(f"Diferente: {numero_1 != numero_2}")
    print(f"Maior: {numero_1 > numero_2}")
    print(f"Menor: {numero_1 < numero_2}")


# Exercicio 22
def exercicio_22():
    idade = int(input("Digite sua idade: "))
    print(f"Maior de idade: {idade >= 18}")


# Exercicio 23
def exercicio_23():
    valor_1 = input("Digite 0 ou 1 para o primeiro valor: ") == "1"
    valor_2 = input("Digite 0 ou 1 para o segundo valor: ") == "1"

    print(f"And: {valor_1 and valor_2}")
    print(f"Or: {valor_1 or valor_2}")
    print(f"Not primeiro valor: {not valor_1}")
    print(f"Not segundo valor: {not valor_2}")


# Exercicio 24
def exercicio_24():
    numero = float(input("Digite um numero: "))
    print(f"Esta entre 10 e 20: {numero >= 10 and numero <= 20}")


# Exercicio 25
def exercicio_25():
    nota = float(input("Digite uma nota: "))
    print(f"Nota valida: {nota >= 0 and nota <= 10}")


# Exercicio 26
def exercicio_26():
    numero_1 = int(input("Digite o primeiro numero: "))
    numero_2 = int(input("Digite o segundo numero: "))

    print(f"Ambos sao positivos: {numero_1 > 0 and numero_2 > 0}")


# Exercicio 27
def exercicio_27():
    numero = int(input("Digite um numero inteiro: "))
    print(f"Positivo e par: {numero > 0 and numero % 2 == 0}")


# Exercicio 28
def exercicio_28():
    numero_1 = float(input("Digite o primeiro numero: "))
    numero_2 = float(input("Digite o segundo numero: "))
    numero_3 = float(input("Digite o terceiro numero: "))

    print(f"O primeiro e maior que o segundo e menor que o terceiro: {numero_1 > numero_2 and numero_1 < numero_3}")


# Exercicio 29
def exercicio_29():
    usuario = input("Digite o nome de usuario: ")
    senha = input("Digite a senha: ")

    print(f"Usuario e senha preenchidos: {usuario != '' and senha != ''}")


# Exercicio 30
def exercicio_30():
    ano = int(input("Digite um ano: "))
    print(f"Ano valido: {ano >= 1900 and ano <= 2100}")


def main():
    exercicio_21()
    exercicio_22()
    exercicio_23()
    exercicio_24()
    exercicio_25()
    exercicio_26()
    exercicio_27()
    exercicio_28()
    exercicio_29()
    exercicio_30()


if __name__ == "__main__":
    main()
