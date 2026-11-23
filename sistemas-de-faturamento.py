class Produto():
    def __init__(self, nome, preco, quantidade=0):
        self.nome = nome

        self.preco = preco
        self._preco = preco

        self.quantidade = quantidade
        self._quantidade = quantidade

    @property
    def preco(self):
        return self._preco
    
    @preco.setter
    def preco(self, novo_preco):
        if novo_preco > 0:
            self._preco = novo_preco
        else:
            print('Erro. O valor não pode ser igual ou menor do que 0.')
            raise ValueError

    @property
    def quantidade(self):
        return self._quantidade

    @quantidade.setter
    def quantidade(self, nova_quantidade):
        if nova_quantidade >= 0:
            self._quantidade = nova_quantidade
        else:
            raise ValueError

    @property
    def valor_total_estoque(self):
        return self._preco * self._quantidade

    def adicionar_estoque(self, nova_quantidade):
        if nova_quantidade <= 0:
            print('Insira valores positivos para adicionar')
            return False

        self.quantidade += nova_quantidade
        return True

    # def remover_estoque(self, qtd):
    #     resultado = self.quantidade - qtd
    #     if resultado > 0:
    #         self.quantidade -= qtd
    #         print('Quantidade removida')
    #     else:
    #         print('Não há saldo suficiente para ser removido')

    def remover_estoque(self, quantidade):
        if quantidade <= 0:
            print('Insira valores positivos para remover')
            return False

        self._quantidade -= quantidade
        return True

p1 = Produto('Celular', 1850.95, 5)

print(p1.nome)
print(p1.preco)
print(p1.quantidade)
print(p1.valor_total_estoque)
p1.preco = 1570.50
p1.quantidade = 8
print(p1.preco)
print(p1.quantidade)
print(p1.valor_total_estoque)
p1.adicionar_estoque(3)
print(p1.quantidade)
p1.remover_estoque(5)
print(p1.quantidade)
p1.remover_estoque(7)
print(p1.quantidade)
