import random
import time
print("Bem-vindo ao Reino de Pythonia!")
nome = input("Digite o nome do seu heroi: ")

print(f"Olá, {nome}! Sua aventura começa agora.")
print(R''''                                                      _
                                                     //
                           _                        //
                        ,-'_`----,_                //
                       (  _~d~~_/ '~-----,        //
                       (_<_~~~~_,----==='        //
                  __    /  ~~~~=--~~~~          //
                 /  \   |   /~~                //
                 \_ |   \   \                 //
                 (_ |    \   \_              //
                   L|     \_   \_           //
                   ||       \_   \_        //
               _____U         \_   \_     //
              |  __ \           \_   \_  //
              |  \_\_|            \_   \//
              |______|              \_ //_
              |_______\               //  \
               |  |    \             //\   \
               |  |     \-_         //  |   \
               |  '-,_ / / ,-______//   |__  \
               \----  '-/_/ /||||_  ~),-   ~--\
                ~\_      /-/_'~~~/\_)/_/       ~\
           _       \_   /  / /~~/ /-__ `-/_  ,   |
         _/ ),--,    \_/  /  | / //   -,__ `/_ | |
        /   ',-, |,_   \_/  / / //    /   \  \// |
       /      _)    )-~~(   |/ /_Z--_/_   /    `/
      |  /    _~) /~    -`--/ /~ \   \ ~-/      |
      | /    ' ~,,--,  (   / /`\__\_--~~~      |
      \|        /      )  / /~~              _/
        \_            / _/ /          \    _/
          \          | // /            | _/
           `-__/     |// /            /_-
              `--,__/ / /          __--
                 _-' / /       __--
              _-'   / /    __--
           _-'     / / __-- --___
        _-'   ___-/ /--  ~~~---__`--,___
      _/   __/,--/ /,--,--_____ _~`-----'-----,
   ,-~ __,- _//_/ //__/__/_/_/_//~~~~--r-,.\  )
  |   /  _/~,/ / /             ~~~~~~~~`-`) | (
  \_,| ./ ,'  / /                       (~  o  )
  |_,|~|_/   / /                         ) _  /
  (_,|~||   / /                          |/ )/
  (_// /|  / /                           / /
  | | ||  / /                            |/
  / | || / /
 /  | ||/ /      
(_ | ,'/ /  
( `/ ||\/              
 \/ | \_
 |  \_  `_
  \ ,-,\,-,`,
   \_\_\\\ \ \
    ~~~~~~~~~~~''')

qtd_intem = int(input("Quantas poção de cura voce deseja comprar ?"))
resp = input("cada poção de cura custa 50 moedas, deseja continuar ? S ou N\n")

if resp == "S":
    total_pocao = qtd_intem * 50
    print(f"Você comprou {qtd_intem} poções e custou ${total_pocao} moedas de ouro")
#--------------------------------Dado-----------------------------------
print("VOCE ENCONTROU UM DRAGÃO !!!!")

dragao_vida = 500
vida_player = 100
pocao = qtd_intem

while dragao_vida > 0:
    time.sleep(1.5)

    print(f"\n--- VIDA DO DRAGÃO: {dragao_vida} | SUA VIDA: {vida_player} --- POÇÂO: {pocao}")

    #Aqui o player faz a escolha se vai atacar ou não
    escolha = input("O que voce desejá fazer !!\n[1] Atacar\n[2] Beber Poção (Custa 1 turno, recupera 15 de vida)")

    turno_valido = False # Para verificar se o jogador não digitou bobagem

    if escolha == "1" or escolha == "Atacar":
        dado = random.randint(1,20) # Escolhe um número aleatório entre 1 e 20
        dragao_vida -= dado
        print(f"⚔️ POW! Você causou {dado} de dano!")
        turno_valido = True


    #3. Verificar vida e usar poção
    elif escolha =="2" or escolha == "Poção":
        if pocao > 0:
            vida_player += 15
            pocao -= 1
            print(f"🧪 Glup! Você recuperou vida. Restam {pocao} poções.")
            turno_valido = True
        else:
            print("🚫 Você não tem mais poções! Perdeu a vez tentando procurar na mochila...")
            turno_valido = True

    else:
        print("Opção inválida! Você tropeçou e perdeu a vez.")


    #1. Verifica se o drgão morreu
    if dragao_vida <= 0:
        print("O DRAGÃO MORREU! VOCÊ VENCEU! 🏆")
        break

    #----- Turno do dragão ------
    print("O Dragão prepara o ataque...")
    time.sleep(1.5)

    dado_drag = random.randint(1, 20)
    vida_player -= dado_drag
    print(f"O dragão causou {dado_drag} de dano em voce !")

    #2. Verificar se você morreu
    if vida_player <= 0:
        print("Game Over... Você virou churrasquinho. 💀")
        break # Sai do loop IMEDIATAMENTE







#---------------------------------------------------------------------------

#-------------------------------Essa é a parte do inventario--------------------------
#inventario = ["Mapa", "Espada", "Maçã"]
#bau = [10, 50, 5, 20]
#total_moedas = 0

#inventario.append("Moeda de Ouro")#Adiciona algo a lista
#inventario.append("Corda")

#if "Maçã" in inventario: #Verifica se dentro da lista a alguma Maçã
#    inventario.remove("Maçã") #Remove um intem da lista
#    print("Nhac! Que delícia.")
#else:
#    print("Você não tem maçã")

#print("--- SEU INVENTÁRIO ---")

#for item in inventario: #O for serve para dizer: "Para cada item na minha mochila, faça isso..."
#    print("Item:", item)

#for carteira in bau:
#    total_moedas += carteira
#    print("Moeda coletada:", carteira)

#print(f"Saco de moedas: ${total_moedas}")
#--------------------------------------------------------------------------------
inventario = ["poção", "poção", "poção", "poção","poção","poção"]