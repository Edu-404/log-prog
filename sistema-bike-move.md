## CENÁRIO PARA RESOLUÇÃO CRONOMETRADA (50 MIN)
“A BikeMove aluga bicicletas elétricas por aplicativo. O ciclista lê o QR Code na estação para desbloquear a bike, o que sempre exige validar pagamento via API externa — quem tiver cupom mensal pode aplicar desconto. A trava IoT só libera bikes com bateria ≥ 20% em até 3s, e o técnico registra reparos na oficina.”

# 2 RFs:
    - O sistema deve permitir que o usuário alugue bicicletas elétricas.
    - O sistema deve permitir que o usuário possa desbloquear a bike.

# 1 RNF:
    - O sistema deve liberar a trava IoT das bikes em até 3s.

# 1 RN:
    - RN01 - Bloquear desbloqueio com bateria < 20%
    - RN02 - O ciclista só pode desbloquear a bike dentro da estação.


## ECU Desbloquear Bicicleta

    Ator Primário: Ciclista
    Ator secundário: Técnico

    Pré-requesito: Ciclista deve estar autenticado

