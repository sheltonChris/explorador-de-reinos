reinos = ["Asgard","Midgard","Vanaheim","Jotunheim","Niflheim","Muspelheim","Alfheim","Nidavellir","Helheim"]

perguntas_oraculo = {
    "Midgard": {
        "pergunta": "Onde o vento carrega o cheiro de terra molhada e os mortais tecem suas sagas sob um céu sempre nublado?",
        "resposta": "midgard",
        "runa": "ᛗ (Mannaz - A Runa da Humanidade)"
    },
    "Asgard": {
        "pergunta": "Qual salão dourado ecoa com o som de taças se chocando e heróis cantando, pairando acima de todos os mundos?",
        "resposta": "asgard",
        "runa": "ᚨ (Ansuz - A Runa da Divindade)"
    },
    "Vanaheim": {
        "pergunta": "Em que plano as florestas cantam sozinhas e os rios obedecem a magias mais antigas que o próprio martelo de Thor?",
        "resposta": "vanaheim",
        "runa": "ᚢ (Uruz - A Runa da Força Vital)"
    },
    "Jotunheim": {
        "pergunta": "Onde o rugido dos gigantes faz tremer montanhas de gelo, e o caos respira como uma tempestade eterna?",
        "resposta": "jotunheim",
        "runa": "ᚦ (Thurisaz - A Runa do Gigante)"
    },
    "Niflheim": {
        "pergunta": "Qual reino é tão frio que até os rios se paralisam em veneno sólido, envolto na névoa que existia antes do tempo?",
        "resposta": "niflheim",
        "runa": "ᛁ (Isa - A Runa do Gelo)"
    },
    "Muspelheim": {
        "pergunta": "De onde vem o clarão que incendeia o horizonte, onde a lava é rio e as cinzas são o chão dos filhos de Surtr?",
        "resposta": "muspelheim",
        "runa": "ᚱ (Raido - A Runa da Jornada de Fogo)"
    },
    "Alfheim": {
        "pergunta": "Que mundo resplandece com luz perpétua, onde os elfos dançam sob rios de prata e a escuridão é uma lenda distante?",
        "resposta": "alfheim",
        "runa": "ᛊ (Sowilo - A Runa do Sol)"
    },
    "Nidavellir": {
        "pergunta": "Nas profundezas onde o sol jamais toca, qual forja divina produz os martelos e anéis que movem os destinos?",
        "resposta": "nidavellir",
        "runa": "ᛞ (Dagaz - A Runa da Forja)"
    },
    "Helheim": {
        "pergunta": "Qual é o reino de silêncio absoluto, coberto por névoa cinzenta, onde os mortos sem glória aguardam sem esperança?",
        "resposta": "helheim",
        "runa": "ᚺ (Hagalaz - A Runa da Ruína)"
    }
}

import random

def oracule(reinos_bloqueados):
    if not reinos_bloqueados:
        print("Você já possui todas as runas.")
        return None
    
    reino_sorteado = random.choice(reinos_bloqueados)
    info = perguntas_oraculo[reino_sorteado]
    
    print("\n--- O Oráculo sussurra ---")
    print(f"Runa: {info['runa']}")
    print(f"Pergunta: {info['pergunta']}")
    
    resposta_jogador = input("Sua resposta: ").lower().strip()
    
    if resposta_jogador == info["resposta"]:
        print("A runa brilha! Um novo portal de revela.")
        return reino_sorteado
    
    else:
        print("O oraculo se cala. Você sente que sua resposta estava errada.")
        return None