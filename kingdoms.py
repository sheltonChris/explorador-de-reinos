reinos = {
    "Midgard": {
        "descricao": "o mundo dos mortais. Aldeias rústicas, florestas densas e mares bravios sob o céu nublado.",
        "conexoes": ["Asgard", "Jotunheim", "Nidavellir", "Helheim"],
    },
    "Asgard": {
        "descricao": "cidade dourada pairando no topo do mundo, onde heróis e deuses celebram vitórias eternas.",
        "conexoes": ["Midgard", "Vanaheim", "Alfheim"],
    },
    "Vanaheim": {
        "descricao": "planícies verdejantes e florestas encantadas, onde os Vanir tecem magias ancestrais de fertilidade.",
        "conexoes": ["Asgard", "Midgard", "Alfheim"],
    },
    "Jotunheim": {
        "descricao": "terras selvagens de montanhas que rasgam as nuvens, ventos uivantes e o gelo eterno dos gigantes.",
        "conexoes": ["Midgard", "Asgard", "Niflheim", "Nidavellir"],
    },
    "Niflheim": {
        "descricao": "planícies de névoa congelante e rios de veneno sólido, o vazio primordial de onde surgiu a escuridão.",
        "conexoes": ["Helheim", "Jotunheim", "Muspelheim"],
    },
    "Muspelheim": {
        "descricao": "uma fornalha incandescente de lava, cinzas e fogo vivo, onde Surtr aguarda o crepúsculo dos deuses.",
        "conexoes": ["Niflheim", "Jotunheim"],
    },
    "Alfheim": {
        "descricao": "domínio dos elfos da luz, onde o sol nunca se põe e a magia flui como rios de prata entre as árvores.",
        "conexoes": ["Asgard", "Vanaheim", "Midgard"],
    },
    "Nidavellir": {
        "descricao": "cavernas e forjas infinitas nas profundezas da terra, onde anões forjam artefatos lendários.",
        "conexoes": ["Midgard", "Jotunheim", "Asgard"],
    },
    "Helheim": {
        "descricao": "reino pálido e silencioso dos mortos sem glória, envolto em névoa cinzenta sob as raízes da árvore.",
        "conexoes": ["Niflheim", "Midgard"],
    }
}


def mostrar_reino(nome_reino):
    
    reino = nome_reino
    info_reino = reinos[nome_reino]
    descricao = info_reino["descricao"]
    conexoes = info_reino["conexoes"]
    borda = "=" *40
    
    
    print(reino, descricao)
    
    print("Saídas:", ", ".join(conexoes))