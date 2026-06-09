cidade = [
    [1, 0, 2, 0, 1],
    [0, 9, 2, 1, 3],
    [1, 0, 1, 9, 2],
    [9, 3, 0, 2, 1],
    [0, 1, 2, 0, 9],
]

casas = 0
hospitais = 0
geradores = 0
areas_destruidas = 0

print("=== MAPA DE MatrixCity ===")
for i in range(len(cidade)):
    for j in range(len(cidade[i])):
        valor = cidade[i][j]
        print(valor, end=" ")

        if valor == 1:
            casas += 1
        elif valor == 2:
            hospitais += 1
        elif valor == 3:
            geradores += 1
        elif valor == 9:
            areas_destruidas += 1

    print()

print()
print("=== RELATÓRIO ===")
print(
    "Casas:",
    casas,
    "| Hospitais:",
    hospitais,
    "| Geradores:",
    geradores,
    "| Áreas destruídas:",
    areas_destruidas,
)

print()
print("=== HOSPITAIS EM PERIGO ===")
for i in range(len(cidade)):
    for j in range(len(cidade[i])):
        if cidade[i][j] == 2:
            em_perigo = False

            if i > 0 and cidade[i - 1][j] == 9:
                em_perigo = True
            if i < len(cidade) - 1 and cidade[i + 1][j] == 9:
                em_perigo = True
            if j > 0 and cidade[i][j - 1] == 9:
                em_perigo = True
            if j < len(cidade[i]) - 1 and cidade[i][j + 1] == 9:
                em_perigo = True

            if em_perigo:
                print(f"Hospital em ({i},{j}): EM PERIGO! Vizinho destruído detectado.")
            else:
                print(f"Hospital em ({i},{j}): SEGURO")

print()
print("=== ALCANCE DOS GERADORES ===")
hospitais_com_energia = 0

for i in range(len(cidade)):
    tem_gerador = False

    for j in range(len(cidade[i])):
        if cidade[i][j] == 3:
            tem_gerador = True

    if tem_gerador:
        hospitais_da_linha = []

        for j in range(len(cidade[i])):
            if cidade[i][j] == 2:
                hospitais_da_linha.append(f"({i},{j})")
                hospitais_com_energia += 1

        if len(hospitais_da_linha) == 0:
            print(f"Gerador na linha {i} → Hospitais atendidos nessa linha: nenhum")
        else:
            print(
                f"Gerador na linha {i} → Hospitais atendidos nessa linha:",
                ", ".join(hospitais_da_linha),
            )

print("Total de hospitais com energia:", hospitais_com_energia)

print()
print("=== ROTAS DE EVACUAÇÃO ===")
existe_rota_segura = False

for i in range(len(cidade)):
    segura = True

    for j in range(len(cidade[i])):
        if cidade[i][j] == 9:
            segura = False

    if segura:
        existe_rota_segura = True
        print(f"Linha {i}: SEGURA ✓")
    else:
        print(f"Linha {i}: BLOQUEADA ✗")

if not existe_rota_segura:
    print("Alerta geral: nenhuma rota segura encontrada.")
