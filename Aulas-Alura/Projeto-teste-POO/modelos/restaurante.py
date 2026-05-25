from modelos.avaliacao import Avaliacao
from modelos.cardapio.item_cardapio import ItemCardapio

class Restaurante:

    restaurantes = []

    def __init__(self, nome, categoria):
        self._nome = nome.title() # o title() é um método de string que coloca a primeira letra de cada palavra em maiúscula
        self._categoria = categoria.upper() # o upper() é um método de string que coloca todas as letras em maiúscula
        self._ativo = False # o _ é uma convenção para indicar que o atributo é privado, ou seja, não deve ser acessado diretamente fora da classe
        self._avaliacao = []
        self._cardapio = []
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f'{self._nome} - {self._categoria}'
    
    @property # o property serve para modificar como o atributo vai ser lido, ou seja, quando for chamado o atributo ativo, ele vai retornar o valor do atributo _ativo
    def ativo(self):
        return '✅' if self._ativo else '❎'
    
    def alternar_estado(self):
        self._ativo = not self._ativo # o not é um operador lógico que inverte o valor booleano, ou seja, se for True vira False, e se for False vira True
    
    @classmethod
    def listar_restaurantes(cls): # o classmethod é um método de classe, ou seja, ele pode ser chamado sem precisar instanciar a classe, e o cls é uma convenção para indicar que o primeiro parâmetro é a própria classe
        print (f'{'Nome'.ljust(20)} | {'Categoria'.ljust(20)} | {'Avaliação'.ljust(20)} | {'Status'.ljust(20)}')
        for restaurante in cls.restaurantes:
            print (f'{restaurante._nome.ljust(20)} | {restaurante._categoria.ljust(20)} | {str(restaurante.media_avaliacoes).ljust(20)} | {restaurante.ativo.ljust(20)}')

    def receber_avaliacao(self, cliente, nota):
        if nota > 0 and nota <= 5:
            avaliacao = Avaliacao(cliente, nota)
            self._avaliacao.append(avaliacao)
        else:
            print('Nota inválida. A nota deve ser entre 1 e 5.')

    @property
    def media_avaliacoes(self):
        if not self._avaliacao:
            return '-'
        soma_das_notas = sum(avaliacao._nota for avaliacao in self._avaliacao)
        quantidade_de_notas = len(self._avaliacao)
        media = round(soma_das_notas / quantidade_de_notas, 1)
        return media

    def adicionar_no_cardapio(self, item):
        print("Tentando adicionar:", item)

        if isinstance(item, ItemCardapio):
            print("Item adicionado!")
            self._cardapio.append(item)
    
    @property
    def exibir_cardapio(self):
        print (f'Cardápio do Restaurante {self._nome}\n')
        for i,item in enumerate(self._cardapio, start=1):
            if hasattr(item, 'descricao'):
                mensagem_prato= f'{i}. Nome: {item._nome} | Preço: R${item._preco:.2f} | Descrição: {item.descricao}'
                print(mensagem_prato)
            else:
                mensagem_bebida = f'{i}. Nome: {item._nome} | Preço: R${item._preco:.2f} | Tamanho: {item._tamanho}'
                print(mensagem_bebida)

