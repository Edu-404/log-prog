## Cenário da Oficina: Clínica MedAgenda

PROBLEMA REAL DO CLIENTE (4H DE MODELAGEM)
“A Clínica MedAgenda agenda consultas por telefone e papel, gerando horários duplicados, filas na recepção e glosas por carteirinha de convênio vencida. O cliente quer um sistema para agendamentos, validação de convênio, atendimento médico e lembretes automáticos via WhatsApp/E-mail.”

# Etapa 1: Levantamento e Ficha RF/RN

1. Stakeholders e Perguntas:

    Stakeholders:
    
        - Paciente (ator primpario)
        - Recepicionista e médico (atores secundários)
        - Desenvolvedores

    Perguntas abertas:
        
        "Como é o atendimento do ínicio ao fim?"
        "O que costuma dar errado nos agendamentos via telefone e papel?"
        "Quando há glosas por carteirinha de convênio vencida, o que acontece?
    
    Perguntas Fechadas:

        "Quanto tempo demora para o atendimento?"
        "Quantos agendamentos ocorrem no horário de pico?"
        "Quantos pacientes são atendidos por dia?"
    

2. Requisitos funcionais (5 RFs):

	- O sistema deve agendar consultas
	
	- O sistema deve validar o convênio do paciente

	- O sistema deve oferecer opções de horários disponíveis para o paciente escolher
	
	- O sistema deve disponibilizar um WhatsApp/E-mail para lembretes.

	- O sistema deve consultar hórarios disponíveis para consultas


3. Requisitos não funcionais (3 RNFs):


    - O sistema deve ser multiplataforma

    - O sistema de funcionar 24h

    - Prontuário só vísivel ao médico logado

	- O sistema deve conter ar-condicionado nas salas de espera e dentro da sala de consulta
	
	- O sistema deve proteger os dados do paciente
	
	- O sistema deve oferecer infraestrutura e insumos adequados


4. Regras de negócio (4 RNs):

    - O paciênte não pode ter faltado 3+ agendamentos



    - O paciênte obrigatoriamente deve ter um convênio regular

	- Não pode haver horários de consulta duplicados


ETAPA 2 -
	
	Fronteira e Atores: 
		Paciente
		Recepcionista
		Médico
		Sistema - API Convênio Validação
		Sitema lembrete - Bot whats / e-mail

	Elipse:
		Agendar consultar
		validar convênio
		Consulta medica 
		lembretes automáticos	

	Fronteira e Atores: 
		Paciente
		Recepcionista
		Médico
		Sistema - API Convênio Validação
		Sitema lembrete - Bot whats / e-mail

	Include:
		Sistema - API Convênio Validação
		Bot whats / 
		
	Extend:
		e-mail - Sitema lembrete

    