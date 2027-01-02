# Vila didática
Caminhos adaptáveis e quatro volumes de edifícios; interiores não modelados.

Dimensões 24×18; unidade 16 px. Use projeto novo com atlas original demo (builtin:demo). Importe layout.json pela opção de layout externo. Não é mapa oficial. Âncora sugerida (12,16), não é campo de spawn do editor.

## Construção manual
1. Crie mapa nas dimensões indicadas e mantenha atlas demo.
2. Crie Piso e Objetos, nessa ordem. Consulte legenda e linhas do JSON para reconstruir as células; ponto é vazio e *N repete.
3. Configure eventos nas posições indicadas. Dados example_* são ilustrativos, não ações implementadas.
4. Confira colisões e exporte layout para comparar semanticamente, não byte a byte.

## Eventos
- Mercador (8,9) — action
- Praça (12,9) — action
- Saída (12,17) — step

## Aceite
Linhas expandem corretamente; referências demo válidas; 352 células alcançáveis a partir da âncora por BFS estática ignorando ocupação por eventos; todos os eventos step alcançáveis e action com vizinho alcançável. Não houve teste no navegador. Não inclui charsets; opcionalmente adicione recursos autorizados seguindo manual.
