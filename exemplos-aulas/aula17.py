def cripto(frase):
    tradutor = ""
    for letra in frase:
        if letra in "A": tradutor = tradutor + "@"
        elif letra in "E": tradutor = tradutor + "3"
        elif letra in "I": tradutor = tradutor + "1"
        elif letra in "O": tradutor = tradutor + "0"
        else:
            tradutor = tradutor + letra

    return tradutor

print(cripto(input("Digite uma frase:")))