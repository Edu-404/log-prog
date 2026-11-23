class Usuario:
    def __init__(self, username, senha):
        self.username = username
        self._senha = ''
        self.senha = senha
        self._tentativas_falhas = 0

    # def cadastro(self):
    #     self.username = str(input('Digite seu nome: '))
    #     self._senha = str(input('Digite sua senha: '))

    @property
    def senha(self):
        return "*" * len(self._senha)

    @senha.setter
    def senha(self, nova_senha):
        nova_senha = nova_senha.replace(' ', '')
        if len(nova_senha) >= 6:
            self._senha = nova_senha
        else:
            ValueError

    @property
    def bloqueado(self):
        if self._tentativas_falhas >= 3:
            return True
        return False

    def autenticar(self, senha_digitada):
        if self.bloqueado:
            print('Conta bloqueadada por tentativas excedidas')
            return False
        if senha_digitada == self._senha:
            self._tentativas_falhas = 0
            return True
        else:
            self._tentativas_falhas += 1
            return False


u1 = Usuario('Darkedinho', '1357911')
u1.senha = '246810'

u1.cadastro()
print(u1.username)
print(u1.senha)
print(len(u1.senha))
print(u1.bloqueado)
print(u1.autenticar('246810'))


print(u1.bloqueado)
