# Eventos, gráficos e movimento

Fonte: validate, normalizeLayout, validateEventVisual, DEFAULT_MOVEMENT.

| Campo | Tipo | Regra |
|---|---|---|
| id | string | R projeto; N layout se ausente, vazio ou não string; único no layout, recomendado no projeto |
| x,y | inteiro | R: 0..width-1 / 0..height-1 |
| name,type | string | R; sem enum de type |
| trigger | string | O: action, step, touch; ausência action |
| data | JSON | O: sem schema no editor; layout usa {} para null/ausente |
| graphic | objeto/null | O |
| movement | objeto/null | O |

Trigger action: botão em vizinho cardinal; step: entrar no tile; touch: tentativa de contato inclusive bloqueado. São intenções, não execução pelo editor. data deve ser declarativo; jogos definem seus próprios contratos.

## graphic (quando não nulo, todos os campos abaixo requeridos)
| Campo | Tipo | Regra |
|---|---|---|
| charset | string | não vazia; existência não validada |
| slot | inteiro | 0–7 |
| direction | string | up,right,down,left |
| frame | inteiro | 0–2 |
| animateIdle | boolean | obrigatório |
| frameMs | inteiro | 50–2000 |

## movement (quando não nulo, todos os campos abaixo requeridos)
| Campo | Tipo | Regra |
|---|---|---|
| type | string | fixed,wander,route |
| stepMs | inteiro | 150–10000 |
| radius | inteiro | 1–32, usado por wander |
| route | array | 0–128 direções; mínimo 1 se type=route |
| loop | boolean | repetição da sequência |
| through | boolean | ignora colisão/ocupação, não limites/raio |

Padrão de movimento na prévia se ausente/null: {type:"fixed",stepMs:600,radius:3,route:[],loop:true,through:false}. Não são defaults individuais para objeto incompleto. Posições repetidas não são rejeitadas por importação. Não usar random/stationary como enum. Não usar números de direção.
