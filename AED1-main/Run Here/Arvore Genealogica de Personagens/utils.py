def imprimir_arvore(no, nivel=0):
    recuo = "  " * nivel
    print(f"{recuo}{no['nome']} ({no['idade']} anos)")

    for filho in no["filhos"]:
        imprimir_arvore(filho, nivel + 1)


def contar_descendentes(no):
    total = 0

    for filho in no["filhos"]:
        total += 1
        total += contar_descendentes(filho)

    return total


def buscar_personagem(no, nome):
    if no["nome"].lower() == nome.lower():
        return no

    for filho in no["filhos"]:
        encontrado = buscar_personagem(filho, nome)

        if encontrado is not None:
            return encontrado

    return None


def calcular_geracao(no, nome, geracao=0):
    if no["nome"].lower() == nome.lower():
        return geracao

    for filho in no["filhos"]:
        resultado = calcular_geracao(filho, nome, geracao + 1)

        if resultado != -1:
            return resultado

    return -1


def listar_nomes(no):
    nomes = [no["nome"]]

    for filho in no["filhos"]:
        nomes += listar_nomes(filho)

    return nomes


def maior_idade(no):
    mais_velho = no

    for filho in no["filhos"]:
        mais_velho_do_ramo = maior_idade(filho)

        if mais_velho_do_ramo["idade"] > mais_velho["idade"]:
            mais_velho = mais_velho_do_ramo

    return mais_velho
