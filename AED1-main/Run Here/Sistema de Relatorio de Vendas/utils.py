def calcular_total(valores):
    """Retorna a soma de uma lista de números."""
    total = 0
    for valor in valores:
        total += valor
    return total


def calcular_media(valores):
    """Retorna a média aritmética de uma lista de números."""
    if len(valores) == 0:
        return 0
    return calcular_total(valores) / len(valores)


def encontrar_maior(valores, nomes):
    """
    Recebe uma lista de valores e uma lista de nomes correspondentes.
    Retorna uma tupla (nome, valor) do maior elemento.
    """
    maior_valor = valores[0]
    maior_nome = nomes[0]

    for i in range(1, len(valores)):
        if valores[i] > maior_valor:
            maior_valor = valores[i]
            maior_nome = nomes[i]

    return maior_nome, maior_valor


def encontrar_menor(valores, nomes):
    """
    Recebe uma lista de valores e uma lista de nomes correspondentes.
    Retorna uma tupla (nome, valor) do menor elemento.
    """
    menor_valor = valores[0]
    menor_nome = nomes[0]

    for i in range(1, len(valores)):
        if valores[i] < menor_valor:
            menor_valor = valores[i]
            menor_nome = nomes[i]

    return menor_nome, menor_valor


def calcular_percentual(valor, total):
    """Retorna o percentual de valor em relação ao total, com 1 casa decimal."""
    if total == 0:
        return 0
    return round((valor / total) * 100, 1)


def formatar_linha(nome, total, media, percentual=None):
    """
    Retorna uma string formatada para o relatório.
    Se percentual for fornecido, inclui na linha.
    """
    media = int(media * 10 + 0.5) / 10
    linha = f"  {nome:<10} | Total: {total:4} un | Média: {media:5.1f}"

    if percentual is not None:
        linha += f" | {percentual:4.1f}%"

    return linha
