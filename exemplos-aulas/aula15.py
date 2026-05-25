amigos = ["João", "Maria", "Pedro", "Ana"]

for i in range(len(amigos)):
    print(f"{i}: {amigos[i]}")

for i in range (5):
    if i == 0:
        print("Primeira iteração")
    elif i == 4:
        print("Última iteração")
    else:
        print(f"Iteração {i}")