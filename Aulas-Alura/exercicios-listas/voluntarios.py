voluntarios = []

while True:
    nome = input("Digite o nome do voluntário (ou 'sair' para encerrar): ")
    if nome.lower() == 'sair':
        break
    else:
        voluntarios.append(nome)

print("Voluntários cadastrados:", voluntarios)