# Catálogo de diagnósticos
Os códigos abaixo são identificadores documentais propostos, não códigos emitidos pela aplicação. Mensagens entre aspas são exemplos literais ou modelos do código. E = rejeição atual; W = aviso proposto; P = depende do fluxo.
| Código | Estado | Condição | Mensagem atual / ação |
|---|---|---|---|
| RMM-001 | E | formato ou versão incorreta | Formato de mapa inválido. / verificar envelope |
| RMM-002 | E | estrutura de projeto inválida | Estrutura inválida. |
| RMM-003 | E | atlas inválido | Atlas inválido. / conferir grade e IDs |
| RMM-004 | E | tile metadata inválido | Metadados de tile inválidos. |
| RMM-005 | E | autotile inválido | Autotile inválido. |
| RMM-006 | E | animação e autotile ativos | Animação e autotile não podem coexistir. |
| RMM-007 | E | frames inválidos | Animação inválida. |
| RMM-008 | E | célula ou camada inválida | Camada ou referência inválida. |
| RMM-009 | E | evento inválido | Evento inválido (posição, tipo ou ativação). |
| RMM-010 | E | gráfico inválido | Gráfico de evento inválido. |
| RMM-011 | E | movimento inválido | Movimento de evento inválido. |
| RMM-012 | E | charset repetido | Charset duplicado. |
| RMM-013 | E | atlas ausente no layout | tileset não carregado; importar atlas correspondente |
| RMM-014 | E | índice de tile fora do atlas | tile não existe; corrigir referência |
| RMM-015 | E | token RLE desconhecido ou inválido | corrigir legenda ou sintaxe |
| RMM-016 | E | expansão RLE incorreta | excede / esperadas células; corrigir contagem |
| RMM-017 | E | rows e cells simultâneos | use rows ou cells, nunca ambos. |
| RMM-018 | P | IDs de camada/evento repetidos | ID duplicado no layout; projeto não verifica |
| RMM-019 | E | conflito de identidade do atlas | pacote não será substituído; não remapear silenciosamente |
| RMM-020 | P | imagem menor que grade | A imagem do pacote é menor que a grade declarada. |
| RMM-021 | P | imagem ausente | mapa pode abrir; usar Religar |
| RMM-022 | W | charset não resolvido | recuperar banco correto |
| RMM-023 | W | eventos sobrepostos | revisar intenção |
| RMM-024 | W | rota bloqueada | revisar colisão, limites e ocupação |
| RMM-025 | W | objetivo inacessível | revisar conectividade e regras do consumidor |
## Formato futuro sugerido
{code, severity, stage, path, message, expected, actual}. path em JSON Pointer (RFC 6901), índices base zero. Mensagens atuais são exceções textuais e normalmente interrompem no primeiro erro; não prometer relatório agregado. Não incluir imagens base64, tokens de autenticação ou dados privados em logs.
