despensa = ['arroz', 'feijão', 'macarrão', 'óleo']
item = input("Digite o nome do item que deseja verificar na dispensa: ").lower()
if item in despensa:
    print(f'O item "{item}" está disponível na despensa.')
else:
    print(f'O item "{item}" não está disponível na despensa.')