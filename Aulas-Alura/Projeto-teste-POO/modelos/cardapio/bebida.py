from modelos.cardapio.item_cardapio import ItemCardapio

class Bebida(ItemCardapio):

    def __init__(self, nome, preco, tamanho):
        super().__init__(nome, preco)
        self._tamanho = tamanho

    def aplicar_desconto(self):
        self._preco -= (self._preco * 0.05) # aplica um desconto de 5% no preço da bebida, ou seja, o preço final será 95% do preço original