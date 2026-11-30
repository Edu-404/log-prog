## Cenário da Oficina: Clínica MedAgenda

PROBLEMA REAL DO CLIENTE (4H DE MODELAGEM)
“A Clínica MedAgenda agenda consultas por telefone e papel, gerando horários duplicados, filas na recepção e glosas por carteirinha de convênio vencida. O cliente quer um sistema para agendamentos, validação de convênio, atendimento médico e lembretes automáticos via WhatsApp/E-mail.”

# Etapa 1: Levantamento e Ficha RF/RN

1. Stakeholders e Perguntas:

    Stakeholders:
		- Dono da Clínica
        - Cliente (ator primpario)
        - Recepicionista e Médico (atores secundários)
			Perguntas: 
				"Qual a principal dor do atendimento atualmente?"
				"O médico deve fazer o registro no sistema ou você quer um sistema para o médico fazer consulta?"
				"Você deseja que os lembretes sejam enviados de mais alguma forma além do whatsapp e e-mail?"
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

	- O sistema deve permitir que o paciente faça agendamentos de consultas
	
	- O sistema deve permitir que seja feita a validação da carteirinha de convênios.

	- O sistema deve permitir que o médico insira dados da consulta no sistema de atendimento.

	- O sistema deve permitir que sejam criados e enviados lembretes para os pacientes

	- O sistema deve permitir que o paciente remarque as consultas

	- O sistema deve oferecer opções de horários disponíveis para o paciente escolher
	
	- O sistema deve disponibilizar um WhatsApp/E-mail para lembretes.

	- O sistema deve consultar hórarios disponíveis para consultas


3. Requisitos não funcionais (3 RNFs):

    - O sistema deve ser multiplataforma

	- O sistema deve proteger os dados dos pacientes de acordo com a LGPD

	- O sistema deve ter botões criados com texto legível pensando em acessibilidade

    - O sistema deve funcionar 24h

    - Prontuário só vísivel ao médico logado


4. Regras de negócio (4 RNs):

	- RN01 - Não deve haver horários de agendamentos duplicados para a mesma localidade ou para o mesmo médico ou para o mesmo paciente.

	- RN02 - Os horários dos agendamentos devem estar dentro do horário de funcionamento da clínica.

	- RN03 - Os lembretes automáticos sobre o agendamento devem ser enviados via e-mail/WhatsApp

	- RN04 - O tempo limite de atraso para o atendimento por parte do paciente deve ser no máximo de 15 minutos.

    - RN05 - O paciênte não pode ter faltado 3+ agendamentos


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

    