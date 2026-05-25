# listas

frutas = ["uva", "goiaba", "laranja", "pessego", "laranja"]
frutas2 = frutas.copy()
frutas[1] = "banana" # troca o item
frutas.append("limão") # insere o item
frutas.insert(1, "tomate") # insere na posicao descrita
frutas.remove("uva")
frutas.pop() # remove o ultimo item

numeros = [1, 10, 4, 55, 89, 43]


frutas.extend(str(n) for n in numeros) # add os numeros no array de frutas e transforma em str

lista_misturadas = ["Julio", 7, True]

frutas.sort() # ordem alfabetica
frutas.reverse() # contrario do outro

print (len(frutas[0]))
print (frutas)
print (frutas.index("laranja")) # mostra a posicao do item
print (frutas.count("laranja"))
print (frutas2)

