from modelos.restaurante import Restaurante
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida


restaurante1 = Restaurante('Restaurante da Praça', 'Comida Caseira')

bebida_suco = Bebida('Suco de Laranja', 5.0, '300ml')
bebida_suco.aplicar_desconto() # aplica o desconto de 5% no preço da bebida, ou seja, o preço final será 95% do preço original

prato_feijoada = Prato('Feijoada', 25.0, 'Feijoada completa com arroz, farofa e couve')
prato_feijoada.aplicar_desconto() # aplica o desconto de 8% no preço do prato, ou seja, o preço final será 92% do preço original

restaurante1.adicionar_no_cardapio(bebida_suco)
restaurante1.adicionar_no_cardapio(prato_feijoada)

def main():
    restaurante1.exibir_cardapio

if __name__ == '__main__':
    main()