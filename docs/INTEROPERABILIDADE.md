# Contrato de interoperabilidade — RMM v1

## Formatos
| format | Conteúdo |
|---|---|
| rpg-map-maker | Projeto completo: dimensões, tilesets, layers, events, charsets usados (opcional) |
| rpg-map-maker-layout | Layout compacto sem imagens, legend, layers, events |
| rpg-map-maker-tileset | Pacote individual com imagem e metadados |
| rpg-map-maker-tileset-bank | Array tilesets completos |
| rpg-map-maker-charset-bank | Array charsets completos |
| rpg-map-maker-context | Catálogo sem imagens e instruções para geração externa |

Todos usam version: 1. Coordenadas base zero, origem superior esquerda, x para direita e y para baixo. Células row-major: y*width+x. Dimensões 4–128; 1–12 camadas; até 100 atlas por mapa, 4096 tiles por atlas. Dimensões lógicas de tile 1–256 px. Bancos até 2000 entradas. Imagens incorporadas são data URLs.

## Tiles e renderização
Referência: {"set":"id-do-atlas","tile":0,"raw":true}. raw é opcional e desativa animação/composição. Cada tile tem id, name, tags, collision, animation (null ou frames e frameMs); autotile opcional. Recorte: x=margin+(tile%columns)*(tileWidth+spacing); y=margin+floor(tile/columns)*(tileHeight+spacing). Camadas são ordenadas de baixo para cima; visible controla desenho. A prévia considera colisão mesmo em camadas ocultas.
Terrenos D usam quatro quadrantes de 8×8 no chipset nativo, 47 formas. Água A1=0, A2=3, B=120; C=123–125; D=240,243,360,363,6,9,126,129,246,249,366,369. IDs são físicos, não LCF. Consulte quarterSources, nativeWaterQuarterSources e tileNeighbors no código para reprodução exata, inclusive continuidade de terreno-pai.

## Layout compacto
```json
{"format":"rpg-map-maker-layout","version":1,"name":"Clareira","width":4,"height":4,"tileWidth":16,"tileHeight":16,"legend":{"g":{"set":"demo","tile":0}},"layers":[{"name":"Terreno","rows":["g*4","g*4","g*4","g*4"]}],"events":[]}
```
Cada linha expande para width células; exatamente height linhas. Ponto é vazio, token*N repete. Alternativa: cells com referências ou null. IDs reais devem existir no catálogo/banco; demo é o atlas demonstrativo.

## Eventos e NPCs
Exemplo ilustrativo (substitua charset-exemplo por ID real):
```json
{"id":"npc-01","x":1,"y":2,"name":"Guarda","type":"NPC","trigger":"action","data":{},"graphic":{"charset":"charset-exemplo","slot":0,"direction":"down","frame":1,"animateIdle":false,"frameMs":150},"movement":{"type":"route","stepMs":600,"radius":3,"route":["right","left"],"loop":true,"through":false}}
```
trigger: action/step/touch; legado action. graphic e movement opcionais. slot 0–7, frame 0–2, direction up/right/down/left, frameMs inteiro 50–2000. movement.type fixed/wander/route, stepMs 150–10000, radius 1–32, route até 128 direções (não vazia para route), loop e through booleanos. Padrão de movimento fixed, 600 ms, raio 3, rota vazia, loop true, through false.
Charset: id, name, source, profile rm2003, characters (oito objetos slot/name/tags), image PNG opcional no projeto e obrigatória no banco. Recorte 24×32: x=(slot%4)*72+frame*24; y=floor(slot/4)*128+directionIndex*32. Ordem de direções up/right/down/left. Animação 0,1,2,1. Sprite ancorado no centro inferior do tile, escala 24/16 por 32/16.
Movimento: mantenha posição inicial separada do estado runtime. A prévia respeita limites sempre, raio Manhattan para wander, colisão e ocupação salvo through. Rota bloqueada tenta novamente; sem pathfinding. Loop reinicia índice, não posição. A engine deve implementar interação, ações de data, persistência e regras próprias. Não execute data como código.

## Integração com jogos
Resolva assets por ID antes de desenhar; nunca por nome ou posição na lista. Separe mapa estático, estado de sessão e estado persistente. Para Avatar Upgrade, a substituição do gráfico do evento Casal por avatar de outro usuário é responsabilidade do jogo. Para Mestre da Carcaça, associe IDs de entidades simuladas aos eventos sem alterar o layout original. Esses exemplos são recomendações de integração, não funções do editor.
