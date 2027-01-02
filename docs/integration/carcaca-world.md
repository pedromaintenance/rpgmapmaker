# Mundo simulado e materialização — proposta
## Identidades
regionId, settlementId, buildingId, actorId e mapId pertencem ao jogo; eventId identifica âncora de autoria. Vínculos explícitos em manifesto externo. NPC fixo pode vincular actorId a eventId; população dinâmica usa pontos de entrada ou áreas autorizadas. Não duplicar ator ao mudar mapa.
## Escalas
Fora da tela: simulação lógica por eventos agendados, sem sprites nem passos por tile. Mapa ativo: materializar subconjunto relevante por localização, atividade e capacidade espacial; demais atores continuam no simulador. Não eliminar habitantes por falta de espaço. Ordem estável e orçamento configurável de entidades visíveis; valores dependem de benchmark.
## Ciclo
Ao entrar, obter snapshot consistente do assentamento, resolver recursos e posições transitáveis, materializar atores. Ao sair, registrar mudanças relevantes uma única vez e devolver representação ao simulador. Autoridade sobre atividade e localização é do mundo, não da animação. Evitar que prévia ou renderização produza recursos.
## Tempo
Relógio lógico e fila de eventos; avanço offline limitado por política explícita, processamento em lotes e checkpoints. Usar identificadores idempotentes para produção, missões e combate. Não executar novamente intervalo já processado. Testar relógio regressivo e sincronização concorrente. RNG determinístico por teste; não exigir determinismo global sem definir ordem.
