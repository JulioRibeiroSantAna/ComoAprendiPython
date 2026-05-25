# Joguinhos de erros e acertos

palavra_secreta = "Pikachu"
palpite = ""
contador = 0
limite_de_tentativas = 5
sair = False

while palpite != palavra_secreta and not sair:
    if contador >= limite_de_tentativas:
        print("Você excedeu o limite de tentativas!")
        sair = True
    else:
        palpite = input("Digite o nome do pokemon: ")
        if palpite == palavra_secreta:
            print ("Parabéns, você acertou!")
        else:
            print ("Errado, tente novamente!")
            contador += 1