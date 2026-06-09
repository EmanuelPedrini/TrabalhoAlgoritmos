from utils import (
    buscar_personagem,
    calcular_geracao,
    contar_descendentes,
    imprimir_arvore,
    listar_nomes,
    maior_idade,
)


familia = {
    "nome": "Aldo", "idade": 80, "filhos": [
        {"nome": "Beatriz", "idade": 55, "filhos": [
            {"nome": "Daniel",  "idade": 30, "filhos": []},
            {"nome": "Elisa",   "idade": 27, "filhos": [
                {"nome": "Hugo", "idade": 5, "filhos": []}
            ]}
        ]},
        {"nome": "Carlos",  "idade": 52, "filhos": [
            {"nome": "Fernanda", "idade": 25, "filhos": []},
            {"nome": "Gabriel",  "idade": 22, "filhos": []}
        ]},
        {"nome": "Diana",   "idade": 48, "filhos": [
            {"nome": "Isabela",  "idade": 20, "filhos": []}
        ]}
    ]
}

print("===== ÁRVORE GENEALÓGICA =====")
print()
imprimir_arvore(familia)
print()
print("==============================")
print()

nome = input("Digite o nome do personagem: ")
personagem = buscar_personagem(familia, nome)

print()
if personagem is not None:
    geracao = calcular_geracao(familia, nome)
    descendentes = contar_descendentes(personagem)

    print("Personagem encontrado:")
    print("  Nome        :", personagem["nome"])
    print("  Idade       :", personagem["idade"], "anos")
    print("  Geração     :", geracao)
    print("  Descendentes:", descendentes)
else:
    print("Personagem não encontrado.")

print()
nomes = listar_nomes(familia)
mais_velho = maior_idade(familia)

print("Todos os membros:", ", ".join(nomes))
print()
print("Total de membros    :", len(nomes))
print("Membro mais velho   :", mais_velho["nome"], f"({mais_velho['idade']} anos)")
print("Descendentes de Aldo:", contar_descendentes(familia))
