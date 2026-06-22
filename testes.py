class Estoque:
    def __init__(self):
        self.__itens = {}

    def adicionar(self, nome, quantidade):
        if nome in self.__itens:
            self.__itens[nome] += quantidade
        else:            
            self.__itens[nome] = quantidade

    def retirar(self, nome, quantidade):
        if nome in self.__itens and self.__itens[nome] >= quantidade:
            self.__itens[nome] -= quantidade
        else:            
            print(f'Estoque de {nome} insuficiente.')

    def mostrar(self):
        print('--- Itens em Estoque ---')

        for indice, chave in enumerate(self.__itens, 1):
            print(f'{indice}. {chave}: {self.__itens[chave]}')

estoque = Estoque()
estoque.adicionar('Pão', 3)  
estoque.adicionar('Salsicha', 2)
estoque.adicionar('Queijo', 5)
estoque.retirar('Pão', 2)
estoque.retirar('Salsicha', 2)
estoque.retirar('Queijo', 4)
estoque.mostrar()          