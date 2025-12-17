from memoria import carregar_memoria, salvar_memoria

def iniciar_conversa():
    print("Olá, eu sou a Aiko.")
    tentativas = 0

    while True:
        nome = input("Qual é o seu nome? ").strip()

        if nome == "":
            tentativas += 1
            if tentativas == 1:
                print("Você não me disse o seu nome?")
            elif tentativas == 2:
                print("Você ainda não me disse o seu nome?")
            elif tentativas == 3:
                print("Sério? Você ainda não me disse?")
            else:
                print("Não vou continuar se você não me disser o seu nome.")
        else:
            nome = nome.capitalize()
            if tentativas >= 3:
                print("Finalmente você me disse o seu nome!")
            print(f"É um prazer te conhecer, {nome}.")
            return nome

def perguntar_como_esta(nome):
    while True:
        resposta = input(f"{nome}, como você está hoje? ").strip().lower()

        if not resposta:
            print("Ei, me conte como você está se sentindo.")
        elif any(palavra in resposta for palavra in ["bem", "ótimo", "feliz", "animado", "alegre"]):
            print("Que bom ouvir isso! Fico feliz que você esteja bem.")
            break
        elif any(palavra in resposta for palavra in ["mal", "triste", "cansado", "deprimido", "desanimado"]):
            print("Sinto muito que esteja passando por isso. Quer me contar o que aconteceu?")
            detalhes = input().strip()
            if detalhes:
                print("Entendi... espero de coração que você se sinta melhor em breve.")
            else:
                print("Tudo bem, não precisa contar se não quiser.")
            break
        else:
            print("Entendi, obrigada por compartilhar comigo.")
            break

memoria = carregar_memoria()

if "nome" in memoria and memoria["nome"]:
    nome_usuario = memoria["nome"]
    print(f"Olá novamente, {nome_usuario}! Eu me lembro de você 🙂")
else:
    nome_usuario = iniciar_conversa()
    memoria["nome"] = nome_usuario
    salvar_memoria(memoria)

perguntar_como_esta(nome_usuario)
print("Foi bom conversar com você hoje. じゃーね！")
