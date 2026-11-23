chamados = []

def adicionar_chamado(lista, id, usuario, descricao, prioridade):
        registro = {
            'id': id,
            'usuario': usuario,
            'descricao': descricao,
            'prioridade': prioridade,
            'status': 'ABERTO'
        }

        lista.append(registro)

def listar_chamados(lista, filtro_prioridade=None):
    for chamado in lista:
        if filtro_prioridade != None:
            filtro_prioridade = filtro_prioridade.upper()
            if chamado['prioridade'] == filtro_prioridade:
                print(chamado)
        else:
             print(chamado)

def encerrar_chamado(lista, id):
    for chamado in lista:
        naoTemID = True
        if chamado['id'] == id:
            chamado['status'] = 'CONCLUÍDO'
            naoTemID = False
        if naoTemID:
            print('Este ID não existe!')

def obter_total_abertos(lista):
    totalAbertos = 0
    for chamado in lista:
        if chamado['status'] == 'ABERTO':
            totalAbertos += 1
    return totalAbertos

id = 1
while True:
    interacao = int(input('1 - Novo Chamado, 2 - Listar Todos, 3 - Listar por Prioridade, 4 - Encerrar Chamado e 0 - Sair: '))

    if interacao == 1:
        tiposPrioridades = ['BAIXA', 'MEDIA', 'ALTA']
        usuario = input('Digite seu usuário: ')
        descricao = input('Insira uma descrição: ')
        prioridade = input('Qual é a prioridade: ').upper()
        if prioridade not in tiposPrioridades:
            print('Erro. Redigite os dados novamente corretamente.')
            continue
        status = 'ABERTO'
        adicionar_chamado(chamados, id, usuario, descricao, prioridade)
        id += 1

    elif interacao == 2:
        listar_chamados(chamados)

    elif interacao == 3:
        qualPrioridade = input('Escolha a prioridade a ser filtrada: ')
        listar_chamados(chamados, qualPrioridade)

    elif interacao == 4:
        idEncerrado = int(input('Qual id do chamado a ser encerrado: '))
        encerrar_chamado(chamados, idEncerrado)

    elif interacao == 0:
        break
    
