# Used Functions!
def Multiple_Inputs(y):
    Inputs = []
    for i in range(y):
        Input = float(input("Type a NUMBER!\n>> "))
        Inputs.append(Input)
    return Inputs


def pt(x):
    print(x)


# Exercicio 11
def exercicio_11():
    Numbers = Multiple_Inputs(2)
    pt(f"Sum: {sum(Numbers)}")
    pt(f"Mult: {Numbers[0] * Numbers[1]}")
    pt(f"Div: {Numbers[0] / Numbers[1]:.2f}")


# Exercicio 12
def exercicio_12():
    Numbers = Multiple_Inputs(3)
    pt(f"Media: {sum(Numbers)/len(Numbers):.2f}")


# Exercicio 13
def exercicio_13():
    Number = Multiple_Inputs(1)
    pt(f"Centimeters: {Number[0]*100}cm")
    pt(f"Milimeters: {Number[0]*1000}mm")


# Exercicio 14
def exercicio_14():
    Base = float(input("Base: "))
    Height = float(input("Height: "))
    pt(f"Area: {Height * Base}")
    pt(f"Perimeter: {(Height * 2) + (Base * 2)}")


# Exercicio 15
def exercicio_15():
    Raio = float(input("Raio: "))
    pt(f"Diametro: {2 * Raio}")
    pt(f"Circunferencia: {(2 * 3.14) * Raio}")
    pt(f"Area: {3.14 * (Raio**2)}")


# Exercicio 16
def exercicio_16():
    Valor = float(input("Valor: "))
    Desconto = float(input("Desconto: "))
    pt(f"Novo Valor: {Valor * (1 - (Desconto/100)):.2f}")


# Exercicio 17
def exercicio_17():
    Valor = float(input("Salario: "))
    Desconto = float(input("Aumento: "))
    pt(f"Novo Salario: {Valor * (1 + (Desconto/100)):.2f}")


# Exercicio 18
def exercicio_18():
    Percorrido = float(input("Km Percorrido: "))
    Gasto = float(input("Litros Gastos: "))
    pt(f"Medio: {Gasto/Percorrido:.2f} Litros / Km")


# Exercicio 19
def exercicio_19():
    Dias = int(input("Dias: "))
    Horas = int(input("Horas: "))
    Minutos = int(input("Minutos: "))
    Total = (Dias * 24 * 60) + (Horas * 60) + Minutos
    pt(f"Total em minutos: {Total}")


# Exercicio 20
def exercicio_20():
    Number_1 = int(input("Primeiro numero inteiro: "))
    Number_2 = int(input("Segundo numero inteiro: "))

    if Number_2 != 0:
        pt(f"Quociente inteiro: {Number_1 // Number_2}")
        pt(f"Resto: {Number_1 % Number_2}")
    else:
        pt("Nao e possivel dividir por zero.")


def main():
    exercicio_11()
    exercicio_12()
    exercicio_13()
    exercicio_14()
    exercicio_15()
    exercicio_16()
    exercicio_17()
    exercicio_18()
    exercicio_19()
    exercicio_20()


if __name__ == "__main__":
    main()
