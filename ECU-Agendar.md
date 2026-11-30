ECU01 - Agendar Consultas

	Ator Primário: Paciente
	Ator Secundário: Médico

	Pré-Requisito: Paciente ou Atendente deve estar autenticado	

	Fluxo Principal:
		1. O paciente informa que deseja agendar uma consulta
		2. O sistema informa as datas disponíveis
		3. O paciente escolhe a data
		4. O sistema valida a data e informa os médicos disponíveis.
		5. O paciente escolhe o médico.
		6. O sistema valida e informa os horários
		7. O paciente escolhe o horário
		8. O sistema valida e pergunta ao cliente se pode agendar a consulta, informando dia, hora e médico.
		9. O paciente confirma.
		10. O sistema realiza o agendamento da consulta
		11. Fim do Caso de Uso.

	Fluxo Alternatio:
		Este fluxo se inicia 6 e o paciente deseja trocar o médico:
		a. O paciente informa que deseja trocar de médico.
		b. O sistema lista os médicos disponíveis
		c. Ir para o item 5 do Fluxo Principal.

	Fluxo de Exceção 1:
		Este fluxo se inicia no item 8 e o sistema informa que o horário não está mais disponível.
		a. O sistema informa que o horário não está mais disponível e pergunta se o Paciente deseja escolher outro horário.
		b. Se o paciente deseja escolher outro horário, ir para o item 7 do Fluxo Principal.
		c. Se o paciente não deseja escolher outro horário, Fim do Caso De Uso

	Fluxo de Exceção 2:
		Este fluxo se inicia no item 9 e o paciente não confirma o agendamento
		a. O paciente informa que deseja cancelar o agendamento
		b. O sistema realiza o cancelamento do agendamento

	Pós-condição: Consulta agendada.
		

	<!-- Fluxo Principal: 
		1) O Paciente entra no site e faz um agendamento
		2) O Sistema valida se o horário está disponível
		3) O Paciente digita o convênio
		4) O sistema valida o convênio
		5) O Sistema marca a consulta no horário escolhido e envia para o Medico o agendamento da consulta -->


	Fluxo Alternativo:
		1- Este fluxo se inicia com a segunda etapa
		a. O Sistema verifica se o horário está disponível
		b. O Sistema oferece  a opção escolher outro horário
		c. Se o Paciente optar por essa opção ele volta para fluxo 1
		d. Se o Paciente optar por não escolher outro
			Agendar : fim do caso de uso