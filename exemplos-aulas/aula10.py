# Instruções Condicionais em python

acordei = True
fome = True

if acordei and fome:
    print ("Eu faço meu café")
elif acordei and fome == False:
    print ("Acordei mas estou sem fome")
else:
    print ("Estou dormindo")

saindo_casa = True
nublado = False

if saindo_casa and nublado:
    print ("Eu vou pegar meu guarda-chuva")
elif saindo_casa and nublado == False:
    print ("Eu pego o óculos de sol")
else:
    print ("Fico em casa")