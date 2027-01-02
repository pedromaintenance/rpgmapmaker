# Ações, combate e transições — proposta
Identificadores ilustrativos, não APIs verificadas.
| Ação | Finalidade |
|---|---|
| enter_building | Interior autorizado |
| exit_building | Exterior e spawn |
| inspect_settlement | Estado agregado |
| inspect_actor | Informações autorizadas |
| open_upgrades | Melhorias disponíveis |
| open_missions | Missões existentes |
| open_rituals | Rituais existentes |
| encounter | Solicitar encontro ao motor de combate |
| return_crypt | Retorno permitido à Cripta |
Eventos action/step/touch conforme D5.1. Payload contém referência, não recompensa, custo ou resultado autoritativo. Combate por turnos, captura e recursos seguem regras do jogo; não conceder zumbi ou diamante por tocar tile. Bloquear comandos duplicados durante transição/combate; resultado aplicado uma vez por ID de encontro. Falha preserva estado anterior. Retorno usa spawn validado. Equipe fixa e missões em andamento permanecem sob controle do jogo.
