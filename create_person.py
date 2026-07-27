import json

def criar_personagem():
    print("Vamos criar seu personagem, você tem 10 pontos pra distribuir entre 3 atributos, força, sabedoria e carisma!")
    
    atributos = {}
    pontos = 10
    nomes_atributos = ["Força", "Sabedoria", "Carisma"]
    
    nome_personagem = input("Nome do guerreiro: ")
    classe = input("Qual a sua classe: ")
    
    for nome in nomes_atributos:
        
        while True:
            print(f"Pontos restantes: {pontos}")
            valor = input(f"{nome.capitalize()}: ")
            if not valor.isdigit():
                print("DIgite um número válido.")
                continue
            valor = int(valor)
            if 0 <= valor <= pontos:
                break
            else:
                print(f"Você só tem {pontos} pontos. Escolha entre 0 e {pontos}.")
        atributos[nome] = valor
        pontos -= valor
    
    personagem = {
        "nome": nome_personagem,
        "classe": classe,
        "atributos": atributos
    }
    
    return personagem
