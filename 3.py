class Livro:
    def __init__(self, titulo, autor, ano_publicacao, disponivel=True):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.disponivel = disponivel
        self.situacao = 'Disponivel'
    
    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            self.situacao = 'Emprestado'
            print(f'O livro "{self.titulo}" foi emprestado com sucesso!')
            return True
        
        print(f'Aviso: O livro "{self.titulo}" já foi esprestado.')
        return False

    def devolver(self):
        if not self.disponivel:
            self.disponivel = True
            self.situacao = 'Disponivel'
            print(f'O livro "{self.titulo}" foi devolvido.')
        else:
            print('O livro não consta como emprestado.')

    def exibir_ficha_tecnica(self):
            print(f'Título: {self.titulo}\t Autor: {self.autor}\t Ano: {self.ano_publicacao}\t Situação: {self.situacao}')

l1 = Livro('Diario de anny frank', 'Anny Frank', 1935)
l2 = Livro('A gaia Ciencia', 'Nietzche', 1989)

l1.exibir_ficha_tecnica()
l2.exibir_ficha_tecnica()

l1.emprestar()
l1.exibir_ficha_tecnica()
l1.emprestar()
l1.devolver()
l1.exibir_ficha_tecnica()

# class Livro:
#     def __init__(self, titulo, autor, ano_publicacao, disponivel=True):
#         self.titulo = titulo
#         self.autor = autor
#         self.ano_publicacao = ano_publicacao
#         self.disponivel = disponivel

#     def emprestar(self):
#         if self.disponivel:
#             self.disponivel = False
#             print(f"O livro '{self.titulo}' foi emprestado com sucesso!")
#         else:
#             print(f"Aviso: O livro '{self.titulo}' já está emprestado.")

#     def devolver(self):
#         if not self.disponivel:
#             self.disponivel = True
#             print(f"O livro '{self.titulo}' foi devolvido com sucesso!")
#         else:
#             print(f"Aviso: O livro '{self.titulo}' já estava disponível.")

#     def exibir_ficha_tecnica(self): 
#         print(f'O Titulo é {self.titulo}')
#         print(f'Autor é {self.autor}')
#         print(f'Disponibilidade - {self.disponivel}')

# livro1 = Livro("Dom Casmurro", "Machado de Assis", 1899)
# livro2 = Livro("O Pequeno Príncipe", "Antoine de Saint-Exupéry", 1943)
# livro1.exibir_ficha_tecnica()
# livro1.emprestar()
# livro1.exibir_ficha_tecnica()
# livro1.devolver()
# livro1.exibir_ficha_tecnica()
