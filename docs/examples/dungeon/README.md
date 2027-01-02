# Masmorra didática
Divisão em câmaras e navegação por passagem central.

Dimensões 20×14; unidade 16 px. Use projeto novo com atlas original demo (builtin:demo). Importe layout.json pela opção de layout externo. Não é mapa oficial. Âncora sugerida (2,7), não é campo de spawn do editor.

## Construção manual
1. Crie mapa nas dimensões indicadas e mantenha atlas demo.
2. Crie Piso e Objetos, nessa ordem. Consulte legenda e linhas do JSON para reconstruir as células; ponto é vazio e *N repete.
3. Configure eventos nas posições indicadas. Dados example_* são ilustrativos, não ações implementadas.
4. Confira colisões e exporte layout para comparar semanticamente, não byte a byte.

## Eventos
- Porta (9,7) — action
- Armadilha (13,7) — step
- Tesouro (16,5) — action

## Aceite
Linhas expandem corretamente; referências demo válidas; 204 células alcançáveis a partir da âncora por BFS estática ignorando ocupação por eventos; todos os eventos step alcançáveis e action com vizinho alcançável. Não houve teste no navegador. Não inclui charsets; opcionalmente adicione recursos autorizados seguindo manual.
