# Estado, transições e persistência — proposta
## Separação
Definição de mapa: camadas, referências, âncoras, configuração de eventos. Estado de sessão: jogador, NPCs, portas, flags, cooldowns. Estado persistente: progresso autorizado, inventário e alterações relevantes. Não sobrescrever JSON de autoria com posições de sessão.
## Identidade
Consumidor atribui mapId estável externo; name não é identificador. Chave de entidade (mapId,eventId), com ID próprio do personagem quando necessário. Revisão de conteúdo independente de version:1 (versão do formato). Manifesto externo associa mapId, revisão, arquivo, recursos e spawns; não é formato oficial do editor.
## Transições
Handler autorizado resolve mapa e spawn de destino. Validar candidato, recursos, permissões e célula; só então trocar mapa e persistir estado conforme política do jogo. Falha mantém mapa anterior. Evitar loops de teleporte por spawn sobre step; bloquear reentrada até saída ou definir spawn livre. Nunca aceitar caminho/URL arbitrário de payload.
## Save
Proposta de envelope do consumidor: saveVersion, mapId, mapRevision, player:{x,y,direction}, entities, flags. Cada jogo define schema e autoridade. Validar IDs, limites, revisão e permissões na carga; migração explícita para eventos removidos ou coordenadas alteradas. Não restaurar timers absolutos sem política de relógio. Backup antes de migração; falha não destrói save anterior. Offline e sincronização são decisões do jogo, não do editor.
