# calculadora

while True:
    opcao = int(input(
        "Escolha uma Opção:\n"
        "0 = Sair \n"
        "1 = Somar \n"
        "2 = Subtrair \n"
        "3 = Multiplicar \n"
        "4 = Dividir \n"
    ))

    if opcao == 0:
        print("Adeussss")
        break

    if opcao >= 1 and opcao <= 4:
        num1 = float(input("Digite o primeiro número:"))
        num2 = float(input("Digite o segundo número:"))

        if opcao == 1:
            resultado = num1 + num2
            print (f"Sua soma foi: {resultado}")

        elif opcao == 2:
            resultado = num1 - num2
            print (f"Sua subtração foi: {resultado}")

        elif opcao == 3:
            resultado = num1 * num2
            print (f"Sua multiplicação foi: {resultado}")

        elif opcao == 4:
            resultado = num1 / num2
            print (f"Sua divisão foi: {resultado}")

        