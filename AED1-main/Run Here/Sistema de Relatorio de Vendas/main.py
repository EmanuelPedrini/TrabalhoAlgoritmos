from utils import (
    calcular_media,
    calcular_percentual,
    calcular_total,
    encontrar_maior,
    encontrar_menor,
    formatar_linha,
)


produtos = ["Produto A", "Produto B", "Produto C", "Produto D"]

dias = ["Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado", "Domingo"]

vendas = [
    [45, 38, 52, 41, 60, 55, 21],
    [30, 42, 35, 48, 39, 55, 29],
    [28, 35, 40, 33, 45, 38, 22],
    [46, 47, 35, 40, 27, 53, 23],
]

totais_produtos = []
medias_produtos = []

for i in range(len(produtos)):
    total = calcular_total(vendas[i])
    media = calcular_media(vendas[i])
    totais_produtos.append(total)
    medias_produtos.append(media)

totais_dias = []
medias_dias = []

for j in range(len(dias)):
    vendas_do_dia = []

    for i in range(len(produtos)):
        vendas_do_dia.append(vendas[i][j])

    total = calcular_total(vendas_do_dia)
    media = calcular_media(vendas_do_dia)
    totais_dias.append(total)
    medias_dias.append(media)

total_geral = calcular_total(totais_produtos)

melhor_produto, total_melhor_produto = encontrar_maior(totais_produtos, produtos)
pior_produto, total_pior_produto = encontrar_menor(totais_produtos, produtos)
melhor_dia, total_melhor_dia = encontrar_maior(totais_dias, dias)
pior_dia, total_pior_dia = encontrar_menor(totais_dias, dias)

print("===== RELATÓRIO DE VENDAS - SEMANA =====")
print()

print("--- Por produto ---")
for i in range(len(produtos)):
    percentual = calcular_percentual(totais_produtos[i], total_geral)
    print(formatar_linha(produtos[i], totais_produtos[i], medias_produtos[i], percentual))

print()
print("--- Por dia ---")
for i in range(len(dias)):
    print(formatar_linha(dias[i], totais_dias[i], medias_dias[i]))

print()
print("-----------------------------------------")
print(f"  Melhor produto : {melhor_produto} ({total_melhor_produto} un)")
print(f"  Pior produto   : {pior_produto} ({total_pior_produto} un)")
print(f"  Melhor dia     : {melhor_dia} ({total_melhor_dia} un)")
print(f"  Pior dia       : {pior_dia} ({total_pior_dia} un)")
