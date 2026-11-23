class Reservatorio:
    def __init__(self, identificacao, capacidade_maxima, nivel_inicial=0):
        self.identificacao = identificacao
        self._capacidade_maxima = capacidade_maxima
        self.nivel_inicial = nivel_inicial

        self._nivel_inicial = nivel_inicial
        self._nivel_atual = nivel_inicial
    
    @property
    def capacidade_maxima(self):
        return self._capacidade_maxima

    @property
    def nivel_atual(self):
        return self._nivel_atual

    @nivel_atual.setter
    def nivel_atual(self, volume):
        if 0 <= volume >= self.capacidade_maxima:
            self._nivel_atual = volume
        else:
            print(f'O novo nível não pode ser negativo.\
                  \nE nem pode ser maior do que a capacidade máxima.')

    @property
    def porcetagem_ocupada(self):
        return self._nivel_atual / self.capacidade_maxima * 100

    @property
    def alerta_nivel_baixo(self):
        if self.porcetagem_ocupada < 20:
            return True

        return False

    def abastecer(self, litros):
        volume_total = self.nivel_atual + litros
        if volume_total < self.capacidade_maxima:
            self.nivel_atual += litros
            return True

        return False

    def consumir(self, litros):
        volume_total = self.nivel_atual - litros
        if volume_total >= 0:
            self.nivel_atual -= litros
            return True
    
        return False

r1 = Reservatorio('Tanque-A', 5000, 1000)
print(f'{r1.identificacao}, {r1.capacidade_maxima}, {r1.nivel_inicial}')
p1 = Reservatorio('Maquina 1', 40, 20)
print(f'Inicio: {p1.nivel_atual}') # isso é o get_nivel_atual() // .property
# p1.get_nivel_atual() -> se fosse com get
p1.nivel_atual = 25 # isso é o set_nivel_atual(25)
print(f'Depois da atualização: {p1.nivel_atual}')
# p1.set_nivel_atual(25) -> se fosse com set
p1.abastecer(5)
print(f'Depois de abastecer: {p1.nivel_atual}')

p1.consumir(10)
print(f'Depois de consumir: {p1.nivel_atual}')


    