    # mtz = []
    # lins = []
    # tt = 0
    
    # col = int(input("Digite a quantidade de Colunas: "))
    # lin = int(input("Digite a quantidade de Linhas: "))

    # for c in range(col):
    #     linn = []
    #     for l in range(lin):
    #         number = float(input("Digite um numero: "))
    #         linn.append(number)
    #     mtz.append(linn)
    # for ln in mtz:
    #     print(ln)

# Gerador randomico de matrizes
import random
def random_mtz(x, y, max):
    mtz = []
    col = x
    lin  = y
    for c in range(col):
        linn = []
        for l in range(lin):
            number = random.randint(-(int(max/2)), max)
            linn.append(number)
        mtz.append(linn)
    return mtz

# Exercicio 79
def exercicio_79():
    mtz = []
    col = 3
    lin  = 3
    for c in range(col):
        linn = []
        for l in range(lin):
            number = float(input("Digite um numero: "))
            linn.append(number)
        mtz.append(linn)
    for ln in mtz:
        print(ln)


# Exercicio 80
def exercicio_80():
    # mtz = []
    # col = 3
    # lin  = 3
    # for c in range(col):
    #     linn = []
    #     for l in range(lin):
    #         number = float(input("Digite um numero: "))
    #         linn.append(number)
    #     mtz.append(linn)

    mtz = random_mtz(3, 3, 100)
    tt = 0
    for ln in mtz:
        for n in ln:
            tt += n
    for ln in mtz:
        print(ln)
    print(tt)
        

# Exercicio 81
def exercicio_81():
    # mtz = []
    # col = 4
    # lin  = 4
    # for c in range(col):
    #     linn = []
    #     for l in range(lin):
    #         number = float(input("Digite um numero: "))
    #         linn.append(number)
    #     mtz.append(linn)

    mtz = random_mtz(4, 4, 100)
    tt = 0
    for i in range(4):
        tt += mtz[i][i]

    for ln in mtz:
        print(ln)

    print(tt)

# [[X, 2, 3, 4], 
#  [1, X, 3, 4], 
#  [1, 2, X, 4], 
#  [1, 2, 3, X]]
 
# Exercicio 82
def exercicio_82():
    # mtz = []
    # col = 3
    # lin  = 3
    ct = 0
    # for c in range(col):
    #     linn = []
    #     for l in range(lin):
    #         number = float(input("Digite um numero: "))
    #         linn.append(number)
    #     mtz.append(linn)

    mtz = random_mtz(3, 3, 100)
    for ln in mtz:
        for i in ln:
            if i%2 == 0:
                ct += 1
    for ln in mtz:
        print(ln)
    print(f"existem {ct} numeros pares")

# Exercicio 83
def exercicio_83():
    # mtz1 = []
    # mtz2 = []
    mtz3 = []
    col = 2
    lin = 2

    # print("Matriz 1")
    # for c in range(col):
    #     linn = []
    #     for l in range(lin):
    #         number = float(input("Digite um numero: "))
    #         linn.append(number)
    #     mtz1.append(linn)

    # print("Matriz 2")
    # for c in range(col):
    #     linn = []
    #     for l in range(lin):
    #         number = float(input("Digite um numero: "))
    #         linn.append(number)
    #     mtz2.append(linn)

    mtz1 = random_mtz(2, 2, 100)
    mtz2 = random_mtz(2, 2, 100)

    print("Matriz 1")
    for ln in mtz1:
        print(ln)

    print("Matriz 2")
    for ln in mtz2:
        print(ln)

    for c in range(col):
        linn = []
        for l in range(lin):
            soma = mtz1[c][l] + mtz2[c][l]
            linn.append(soma)
        mtz3.append(linn)

    print("Matriz soma")
    for ln in mtz3:
        print(ln)

# Exercicio 84
def exercicio_84():
    # mtz = []
    col = 3
    lin = 3

    # for c in range(col):
    #     linn = []
    #     for l in range(lin):
    #         number = float(input("Digite um numero: "))
    #         linn.append(number)
    #     mtz.append(linn)

    mtz = random_mtz(3, 3, 100)

    maior = mtz[0][0]
    maior_linha = 0
    maior_coluna = 0

    for c in range(col):
        for l in range(lin):
            if mtz[c][l] > maior:
                maior = mtz[c][l]
                maior_linha = c
                maior_coluna = l

    for ln in mtz:
        print(ln)

    print(f"Maior valor: {maior}")
    print(f"Linha: {maior_linha}")
    print(f"Coluna: {maior_coluna}")


# Exercicio 85
def exercicio_85():
    # mtz = []
    col = 4
    lin = 4

    # for c in range(col):
    #     linn = []
    #     for l in range(lin):
    #         number = float(input("Digite um numero: "))
    #         linn.append(number)
    #     mtz.append(linn)

    mtz = random_mtz(4, 4, 100)

    for ln in mtz:
        print(ln)

    for c in range(col):
        soma = 0
        for l in range(lin):
            soma += mtz[c][l]
        print(f"Soma da linha {c}: {soma}")


# Exercicio 86
def exercicio_86():
    # mtz = []
    mtzt = []
    col = 3
    lin = 4

    # for c in range(col):
    #     linn = []
    #     for l in range(lin):
    #         number = float(input("Digite um numero: "))
    #         linn.append(number)
    #     mtz.append(linn)

    mtz = random_mtz(3, 4, 100)

    for l in range(lin):
        linn = []
        for c in range(col):
            linn.append(mtz[c][l])
        mtzt.append(linn)

    print("Matriz original")
    for ln in mtz:
        print(ln)

    print("Matriz transposta")
    for ln in mtzt:
        print(ln)


def main():
    exercicio_79()
    exercicio_80()
    exercicio_81()
    exercicio_82()
    exercicio_83()
    exercicio_84()
    exercicio_85()
    exercicio_86()


if __name__ == "__main__":
    main()
