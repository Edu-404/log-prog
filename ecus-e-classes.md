## ECU01 Consultar Labs

    Ator Primário: Professor
    Ator Secundário: Coordenação acadêmica

    Pré-requesito: 
    1. Professor logado
    2. Os laboratóris devem estar previamente cadastrados e ativos

    Fluxo Principal:
        1. Professor informa a data e o horário
        2. Sistema valida a data, de acordo com a RN01 e o horário, de acordo com a RN02, e pergunta quantos alunos a turma tem.
        3. O professor informa a capacidade mínima necessária de lotação do laboratório
        4. O sistema valida a capacidade de acordo com a RN07, e exibe a lista de laboratórios disponíveis com local, capacidade máxima e recursos.
        5. Fim do caso de uso

    Pós-condição: - (Não tem uma ação específica que mudou o sistema)

    Fluxo de exceção 1:
        Este fluxo se inicia no item 1 do fluxo principal quando não há salas disponíveis
        a. Sistema informa que não há salas disponíveis
        b. Fim do caso de uso


## ECU03 Cancelar Reserva 

    Ator Primário: Professor
    Ator Secundário: Coordenação acadêmica

    Pré-requesito: Professor logado e sala reservada
    
    Fluxo Principal:
        1. Professor cancela reserva
        2. Sistema valida e pede confirmação de cancelamento
        3. Professor confirma cancelamento
        4. Sistema valida
        5. Fim do caso de uso

    Pós-condição: Reserva cancelada

    Fluxo de exceção:
        Este fluxo se inicia no item 3 do fluxo principal quando o Professor decidi não confirmar o cancelamento da reserva.
        a. Professor não confirma o cancelamento e mantém a reserva da sala
        b. O sistema valida
        c. Fim do caso de uso
    
    Fluxo Alternativo:
        Este fluxo se inicia no item 4 do fluxo principal quando o sistema valida o cancelamento da reserva e oferece opção do Professor consultar outras salas para reservar.

        a. Sistema valida cancelamento da reserva e oferece a opção do Professor consultar outras salas.
        b. Se o professor decidir consultar outras salas, include Consultar Labs, caso contrário, fim do caso de uso.