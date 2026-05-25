import aula17
# from aula17 import cripto

def arquivo_escrita():

    empregados_file = open("empregados.txt", "a")
    empregados_file.write("Julio, 19\n")

    linhas = list()
    linhas.append("Alisson, 45\n")
    empregados_file.writelines(linhas)

    empregados_file.close()

def arquivo_leitura():

    empregados_file = open("empregados.txt", "r")
    conteudo = empregados_file.read()
    print(conteudo)

    empregados_file.close()


arquivo_escrita()
arquivo_leitura()

aula17.cripto(input("Digite uma frase para criptografar: "))

# r = leitura
# w = escrita (sobrescreve o arquivo)
# a = escrita, insere novos dados no final do arquivo
# r+ = leitura e escrita
# x = escreve somente se o arquivo não existir (cria um novo)

