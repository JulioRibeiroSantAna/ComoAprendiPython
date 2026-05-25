from modelos.cardapio.item_cardapio import ItemCardapio

class Prato(ItemCardapio):

    def __init__(self, nome, preco, descricao):
        super().__init__(nome, preco) #super() chama o construtor da classe pai (ItemCardapio) para inicializar os atributos nome e preco
        self.descricao = descricao
    
    def __str__(self):
        return self._nome
    
    def aplicar_desconto(self):
        self._preco -= (self._preco * 0.08) # aplica um desconto de 8% no preço do prato, ou seja, o preço final será 92% do preço original