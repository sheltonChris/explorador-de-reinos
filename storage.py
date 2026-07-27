import json
from create_person import criar_personagem

def carregar_herois():
    try:
        with open("herois.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    
def salvar_herois(lista_herois):
    with open("herois.json", "w", encoding="utf-8") as f:
        json.dump(lista_herois, f, ensure_ascii=False, indent=4)




while True:
        print("---------")
        print("Olá, o que deseja fazer")
        print("1. Criar novo herói")
        print("2. Ver heróis")
        print("3. Sair")
        opcao = input("Escolha: ").strip().lower()
        
        if opcao in ("1", "criar novo heroi"):
            lista = carregar_herois()
            novo = criar_personagem()
            lista.append(novo)
            salvar_herois(lista)
            
    
        elif opcao in ("2", "ver herois"):
            herois = carregar_herois()
            if not herois:
                print("O salão está vazio.")
            else:
                print("=== HERÓIS FORJADOS ===")
                for heroi in herois:
                    print(f"Nome:{heroi['nome']} | Classe: {heroi.get('classe')}")
                    print(f"Atributos: Força {heroi['atributos']['Força']}, Sabedoria {heroi['atributos']['Sabedoria']}, Carisma {heroi['atributos']['Carisma']}")
                    print("---")
        
        elif opcao in ("3", "sair"):
            print("Saindo da forja de heróis.")
            break
        else:
            print("Digite uma opção")
            