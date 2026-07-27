from kingdoms import reinos, mostrar_reino
from oracule import oracule

locais_desbloqueados = ["Midgard"]
borda = "=" *80
reino_atual = "Midgard"

print(borda)
print ("Olá viajante, vejo que Heimdall te abençoou com acesso a Yggdrasil, escolha seu destino")
print(borda)
print("Ações: Viajar || Localização || Oraculo || Sair")
while True:
    print(borda)
    acoes = input("Escolha para onde deseja fazer: ").lower()
    
    if acoes == "localizacao":
        print(borda)
        print(f"{reino_atual}")
    
    elif acoes == "sair":
        print("Um bom descanso viajante")
        break
    
    elif acoes == "viajar":
        conexoes = reinos[reino_atual]["conexoes"]
        mostrar_reino(reino_atual)
        
        print(f"\nSuas runas atuais {locais_desbloqueados} \n ")
        
        destino = input("Diga para onde deseja ir, viajante: ").capitalize()
        
        if destino == reino_atual:
            print(borda)
            print("\nVocê já esta nesse reino viajante.")
        
        elif destino in conexoes and destino in locais_desbloqueados:
            print(borda)
            reino_atual = destino
            
            mostrar_reino(reino_atual)
            
        elif destino in conexoes and  destino not in locais_desbloqueados:
            print(borda)
            print("Você ainda não tem as runas para este reino")
        else:
            print(borda)
            print("Não há caminho para este reino a partir daqui.")
            
    
    elif acoes == "oraculo":
        
        todos_reinos = list(reinos.keys())
        bloqueados = [r for r in todos_reinos if r not in locais_desbloqueados]
        reino_desbloqueado = oracule(bloqueados)
        if reino_desbloqueado:
            locais_desbloqueados.append(reino_desbloqueado)
            print(f"Agora você pode viajar para {reino_desbloqueado}")