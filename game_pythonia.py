import random
import time
print(r'''          /\
         /**\
        /****\   /\
       /      \ /**\
      /  /\    /    \        /\    /\  /\      /\            /\/\/\  /\
     /  /  \  /      \      /  \/\/  \/  \  /\/  \/\  /\  /\/ / /  \/  \
    /  /    \/ /\     \    /    \ \  /    \/ /   /  \/  \/  \  /    \   \
   /  /      \/  \/\   \  /      \    /   /    \
__/__/_______/___/__\___\__________________________________________________''')
print("BEM VINDO A PYTHONLADIA !!")
name_user = input("O avenutrito levanta-se meio desacordade e mal consegue lembrar o propio nome, qual é seu nome ?\n Digite o nome do aventureiro: ")

inventario = ["corda", "maça1", "maça2", "espada simples"]
saco_de_ouro = 5
pocao = 2

verificar_o_inventario = input("Deseja verificar o inventario ? S ou N")

if verificar_o_inventario == "S":
    print("--- SEU INVENTÁRIO ---")
    for item in inventario:
        print(f"Item: {item}")
else:
    print("OK! Vamos seguir o caminho")


#---------------------------AQUI VAMOS INICIAR O JOGO-------------------------------
vida_aventureiro = 100
escolha_caminho = input(f"Ao seguir caminhando pelo floresta o {name_user} ve 3 caminhos diferentes, um quem da pra se ver um riacho, um seguindo a estrada reta e o outro por uma caverna. Qual dos caminhos vai seguir {name_user}?\n [1]Riacho ---- [2]Estrada ---- [3]Caverna: ")

#-------AQUI FICA A ESCOLHA DA LUTA CONTRA A SERPENTE-------------


if escolha_caminho == "1":
    print("Ao seguir o rio encontra uma ostra no meio do rio")
    print(r'''__..--..__
   ,/'_..-\|/-.._`\
  //_/(   \|/   )\_\\
 ||'  \\   |   //  '||
  \\   \\  |  //   //
   `\   \`.|.'/   /'
     `--..___..--`''')
    escolha_arirostra = input("Voce meio curioso pensa, 'Tento abrir essa ostra para ver o quem tem dentro?'S ou N")
    if escolha_arirostra == "S":
        vida_serpente = 150  # A serpente só nasce AQUI dentro
        print("SURGE UMA SERPENTE DA AGUA PARA DENFENDER A OSTRA")
        print(f"\n--- VIDA DO SERPENTE: {vida_serpente} | SUA VIDA: {vida_aventureiro}")

        while vida_serpente > 0:
            time.sleep(1.5)

            print(f"\n--- VIDA DO DRAGÃO: {vida_serpente} | SUA VIDA: {vida_aventureiro} --- POÇÂO: {pocao}")

            # Aqui o player faz a escolha se vai atacar ou não
            escolha = input(
                "O que voce desejá fazer !!\n[1] Atacar\n[2] Beber Poção (Custa 1 turno, recupera 15 de vida)")

            turno_valido = False  # Para verificar se o jogador não digitou bobagem

            if escolha == "1" or escolha == "Atacar":
                dado = random.randint(5, 20)  # Escolhe um número aleatório entre 1 e 20
                vida_serpente -= dado
                print(f"⚔️ POW! Você causou {dado} de dano!")
                turno_valido = True


            # 3. Verificar vida e usar poção
            elif escolha == "2" or escolha == "Poção":
                if pocao > 0:
                    vida_aventureiro += 15
                    pocao -= 1
                    print(f"🧪 Glup! Você recuperou vida. Restam {pocao} poções.")
                    turno_valido = True
                else:
                    print("🚫 Você não tem mais poções! Perdeu a vez tentando procurar na mochila...")
                    turno_valido = True

            else:
                print("Opção inválida! Você tropeçou e perdeu a vez.")

            # 1. VERIFICA SE A SERPENTE MORREU --------------------

            if vida_serpente <= 0:
                print("A SERPENTE MORREU! VOCÊ VENCEU! 🏆")

                #------------------------------------

                # --- ÁREA DO LOOT ---
                print("Você encontrou uma PÉROLA MÁGICA e 50 MOEDAS DE OURO!")
                inventario.append("Pérola Mágica")  # Adiciona na lista
                saco_de_ouro += 50  # Soma no dinheiro
                # --------------------

                break  # Sai do loop

            # ----- Turno dda serpente ------
            print("A serpente prepara o ataque...")
            time.sleep(1.5)

            dado_drag = random.randint(2, 15)
            vida_aventureiro -= dado_drag
            print(f"A serpente causou {dado_drag} de dano em voce !")

            # 2. Verifica se a serpente morreu
            if vida_aventureiro <= 0:
                print("Game Over... Você virou churrasquinho. 💀")
                break  # Sai do loop IMEDIATAMENTE

#----------------------------------Batalha_Lobisomem---------------------------------

elif escolha_caminho == "2":
    print("\n--- A ESTRADA ---")
    print("Você segue pela estrada de terra e ouve gritos à frente.")
    print("Bandidos estão assaltando uma carroça de mercador!")

    escolha_estrada = input("O que você faz? [1] Ajudar o Mercador | [2] Ignorar e Seguir: ")
    if escolha_estrada == "1":
        print("Você saca sua arma e corre para ajudar!")
        print("o bandido te olha com raiva e começa a se contorce e depois de alguns segundos se transforma em um Lobisomem")
        vida_lobisomem = 200

        while vida_lobisomem > 0:
            time.sleep(1.5)

            print(f"\n--- VIDA DO LOBISOMEM: {vida_lobisomem} | SUA VIDA: {vida_aventureiro} --- POÇÂO: {pocao}")

            # Aqui o player faz a escolha se vai atacar ou não
            escolha = input(
                "O que voce desejá fazer !!\n[1] Atacar\n[2] Beber Poção (Custa 1 turno, recupera 15 de vida)")

            turno_valido = False  # Para verificar se o jogador não digitou bobagem

            if escolha == "1" or escolha == "Atacar":
                dado = random.randint(5, 20)  # Escolhe um número aleatório entre 1 e 20
                vida_lobisomem -= dado
                print(f"⚔️ POW! Você causou {dado} de dano!")
                turno_valido = True


            # 3. Verificar vida e usar poção
            elif escolha == "2" or escolha == "Poção":
                if pocao > 0:
                    vida_aventureiro += 15
                    pocao -= 1
                    print(f"🧪 Glup! Você recuperou vida. Restam {pocao} poções.")
                    turno_valido = True
                else:
                    print("🚫 Você não tem mais poções! Perdeu a vez tentando procurar na mochila...")
                    turno_valido = True

            else:
                print("Opção inválida! Você tropeçou e perdeu a vez.")

            # 1. VERIFICA SE O LOBISOMEM MORREU --------------------

            if vida_lobisomem <= 0:
                print("O LOBISEM MORREU! VOCÊ VENCEU! 🏆")

                #------------------------------------

                # --- ÁREA DO LOOT ---
                print("Você coletou o Sangue de Lobisomem!")
                inventario.append("Sangue de Lobisomem")  # Adiciona na lista
                # --------------------

                break  # Sai do loop

            # ----- Turno dda lobisomem ------
            print("O lobisomem prepara o ataque...")
            time.sleep(1.5)

            dado_drag = random.randint(2, 15)
            vida_aventureiro -= dado_drag
            print(f"O lobisomem causou {dado_drag} de dano em voce !")

            # 2. Verifica se o lobisomem morreu
            if vida_aventureiro <= 0:
                print("Game Over... Você virou lanchinho. 💀")
                break  # Sai do loop IMEDIATAMENTE

            elif escolha_estrada == "2":
                print("Você decide que não é problema seu e passa de fininho...")

#----------------------------------------------------------------------------------------

elif escolha_caminho == "3":
    print("\n--- A CAVERNA ---")
    print("Está muito escuro e cheira a... urso molhado.")