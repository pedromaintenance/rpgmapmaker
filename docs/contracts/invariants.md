# Invariantes semânticos — D3.3
Baseline v0.3.4, index.html blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. E = imposto pelo editor; P = parcial; R = recomendação futura. Não é implementação.
| ID | Invariante | Estado | Evidência |
|---|---|---|---|
| S01 | cells.length = width*height | E | validate, normalizeLayout |
| S02 | rows.length = height e cada expansão = width | E | normalizeLayout |
| S03 | token definido ou ponto; repetição positiva segura | E | normalizeLayout |
| S04 | atlas IDs únicos | E | validate |
| S05 | layer/event IDs únicos | P | layout sim, projeto não |
| S06 | tile.id = índice; tiles.length = columns*rows | E | validate |
| S07 | set resolve atlas e tile dentro de seus limites | E | layoutRef, validate |
| S08 | coordenadas dentro das dimensões reais | E | validate |
| S09 | frames de animação dentro do atlas | E | validate |
| S10 | âncora autotile igual ao índice; geometria válida; água tipo correspondente | E | validate, validAuto, isNativeChipset |
| S11 | identidade de atlas compatível na fusão | E | checkTilesetIdentity |
| S12 | charset ID resolve recurso e slot | P | slot validado, resolução não |
| S13 | charset IDs únicos no projeto | E | validate |
| S14 | eventos sem sobreposição | R | importação não impede |
| S15 | imagem decodificável e dimensões suficientes | P | verifyTilesetImage no pacote; projeto só prefixo |
| S16 | imagem charset 288×256 | P | importação PNG, não checkCharset isolado |
| S17 | payload interpretável pelo jogo | R | data livre |
| S18 | rota executável | R | preview bloqueia passos, não certifica rota |
| S19 | acesso a objetivos e saídas | R | runtime consumidor |
| S20 | assets autorizados e disponíveis | R | responsabilidade de autoria |
## Ordem recomendada
Parse JSON; schema de autoria; resolver catálogo local; verificar geometria, referências e identidade; normalizar; verificar imagens; auditar operação. Não modificar o mapa automaticamente. Uma falha de acesso ao banco não prova inexistência do recurso. Banco privado Google Apps permanece futuro, não faz parte da resolução atual.
