# ============================================================
#  OPERADORES
# ============================================================


# ============================================================
#  1) OPERADORES ARITMÉTICOS
# ============================================================

a = 10
b = 3

print(a + b)   # +  -> Soma (10 + 3 = 13)
print(a - b)   # -  -> Subtração (10 - 3 = 7)
print(a * b)   # *  -> Multiplicação (10 * 3 = 30)
print(a / b)   # /  -> Divisão com resultado decimal (10 / 3 = 3.333...)
print(a // b)  # // -> Divisão inteira (remove a parte decimal) (10 // 3 = 3)
print(a % b)   # %  -> Resto da divisão (10 % 3 = 1)
print(a ** b)  # ** -> Potência (10 elevado a 3 = 1000)


# ============================================================
#  2) OPERADORES DE COMPARAÇÃO (RELACIONAIS)
# ============================================================

print(a == b)  # == -> Igual a
print(a != b)  # != -> Diferente de
print(a > b)   # >  -> Maior que
print(a < b)   # <  -> Menor que
print(a >= b)  # >= -> Maior ou igual
print(a <= b)  # <= -> Menor ou igual

# Esses operadores sempre retornam: True ou False


# ============================================================
#  3) OPERADORES LÓGICOS
# ============================================================

x = True
y = False

print(x and y)  # and -> Retorna True se os DOIS forem verdadeiros
print(x or y)   # or  -> Retorna True se pelo menos UM for verdadeiro
print(not x)    # not -> Inverte o valor (True vira False)


# ============================================================
#  4) OPERADORES DE ATRIBUIÇÃO
# ============================================================

n = 5

n += 3   # n = n + 3
n -= 2   # n = n - 2
n *= 4   # n = n * 4
n /= 2   # n = n / 2
n //= 2  # n = n // 2
n %= 3   # n = n % 3
n **= 2  # n = n ** 2

# Eles servem para atualizar o valor da variável


# ============================================================
#  5) OPERADORES DE ASSOCIAÇÃO (MEMBERSHIP)
# ============================================================

lista = ["maçã", "banana", "uva"]

print("banana" in lista)       # in -> Verifica se existe na lista
print("laranja" not in lista)  # not in -> Verifica se NÃO existe


# ============================================================
#  6) OPERADORES DE IDENTIDADE
# ============================================================

a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)      # is -> Verifica se ocupam o MESMO espaço na memória
print(a is not c)  # is not -> Verifica se NÃO são o mesmo objeto

# Mesmo que tenham o mesmo valor, podem ser objetos diferentes.


# ============================================================
#  7) OPERADOR TERNÁRIO (CONDICIONAL EM UMA LINHA)
# ============================================================

idade = 18

resultado = "Maior de idade" if idade >= 18 else "Menor de idade"
print(resultado)

# Estrutura:
# valor_se_verdadeiro if condição else valor_se_falso


# ============================================================
#  EXTRA: OPERADORES BITWISE (BINÁRIOS)
# ============================================================

a = 5   # 101 em binário
b = 3   # 011 em binário

print(a & b)  # AND binário
print(a | b)  # OR binário
print(a ^ b)  # XOR binário
print(~a)     # NOT binário (inverte bits)
print(a << 1) # Desloca bits para esquerda
print(a >> 1) # Desloca bits para direita