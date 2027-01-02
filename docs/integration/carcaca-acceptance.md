# Aceite Mestre da Carcaça — casos propostos
Não executados. Usar dados sintéticos e comparar com simulador real após inspeção.
| ID | Cenário | Esperado |
|---|---|---|
| MC01 | entrar em assentamento | snapshot consistente |
| MC02 | sair e voltar | ator não duplicado |
| MC03 | população excede capacidade visual | população lógica preservada |
| MC04 | simulação fora da tela | progresso sem renderização |
| MC05 | mapa aberto sem ação | nenhuma produção duplicada |
| MC06 | melhoria comprada | custo e efeito únicos |
| MC07 | compra repetida | idempotência |
| MC08 | melhoria bloqueia saída | rejeição ou variante segura |
| MC09 | ator sem gráfico | fallback autorizado |
| MC10 | recurso ausente | diagnóstico |
| MC11 | interior inválido | mapa anterior preservado |
| MC12 | encontro repetido | um combate ativo |
| MC13 | resultado reenviado | recompensa única |
| MC14 | retorno da batalha | spawn válido |
| MC15 | avanço offline | intervalos sem duplicação |
| MC16 | relógio regressivo | sem produção negativa ou repetida |
| MC17 | sincronização concorrente | política explícita de conflito |
| MC18 | revisão de mapa alterada | migração ou falha segura |
| MC19 | milhares de atores sintéticos | medir tempo, memória e fila |
| MC20 | visita sem microgerenciamento | melhorias e resultados observáveis |
## Benchmark proposto
Cargas de 1000, 5000 e 10000 atores lógicos; medir p50/p95 de atualização, memória, tempo de materialização, backlog e integridade após save/load. Não fixar FPS ou limite sem dispositivo e medição. Registrar desktop/mobile, versão e seed. Nenhuma meta de desempenho certificada.
