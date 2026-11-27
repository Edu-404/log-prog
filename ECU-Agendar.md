ECU01 - Agendar
	Principal - 
		Ator Principal: Paciente
		Secundário: Médico
		Pre- Condições: Convênio valido e sem bloqueio
		
		Fluxo Principal: 
		  1) O Paciente entra no site e faz um agendamento
		  2) O Sistema valida se o horário está disponível
		  3) O Paciente digita o convênio
		  4) O sistema valida o convênio
		  5) O Sistema marca a consulta no horário escolhido e envia para o Medico o agendamento da consulta


		Fluxo Alternativo:
			1- Este fluxo se inicia com a segunda etapa
			a. O Sistema verifica se o horário está disponível
			b. O Sistema oferece  a opção escolher outro horário
			c. Se o Paciente optar por essa opção ele volta para fluxo 1
			d. Se o Aluno optar por não escolher outro
			   Agendar : fim do caso de uso