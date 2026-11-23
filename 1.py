import csv

try:
    with open('pedidos.csv', 'r', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=';')
        faturamentoBrutoTotal = 0
        todalDescontos = 0
        faturamentoLiquidoTotal = 0
        maiorAtual = 0
        idMaior = 0
        clienteMaior = ''
        produtoMaior = ''
        quantidadeMaior = 0
        precoMaior = 0

        for produto in leitor:
            id_pedido = produto['id_pedido']
            cliente = produto['cliente']
            quantidade = produto['quantidade']
            preco_unitario = produto['preco_unitario']
            
            valorBruto = float(quantidade) * float(preco_unitario)
            faturamentoBrutoTotal += valorBruto

            desconto = 0.00

            if int(quantidade) >= 10:
                desconto = 10 / 100 * valorBruto
            elif 6 <= int(quantidade) <= 9:
                desconto = 5 / 100 * valorBruto
            else:
                desconto = 0.00

            todalDescontos += desconto

            valorLiquido = valorBruto - desconto

            dadosMaiorLiquido = {}
            if valorLiquido > maiorAtual:
                maiorAtual = valorLiquido
                idMaior = id_pedido
                clienteMaior = cliente
                produtoMaior = produto['produto']
                quantidadeMaior = quantidade
                precoMaior = preco_unitario
                


            faturamentoLiquidoTotal += valorLiquido
            status = 'PADRÃO'

            if valorLiquido >= 1000.00:
                status = 'PREMIUM'
            
            print(f'ID: {id_pedido}\tCliente: {cliente}\tValor bruto: {valorBruto:.2f}\tDesconto: {desconto:.2f}\tValor líquido: {valorLiquido:.2f}')
            valorBruto = 0
        print()
        print('=' * 200)
        print(f'Faturamento bruto total: {faturamentoBrutoTotal:.2f}, Total de descontos: {todalDescontos:.2f}, Faturamento líquido total: {faturamentoLiquidoTotal:.2f},')
        print(f'Dados do maior pedido: ID: {idMaior}, CLIENTE: {clienteMaior}, PRODUTO: {produtoMaior}, QUANTIDADE: {quantidadeMaior}, PREÇO UNITÁRIO: {maiorAtual}')

except FileNotFoundError:
    print('Arquivo não encontrado')