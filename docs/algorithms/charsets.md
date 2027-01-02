# Referência algorítmica — v0.3.4

Fonte: index.html, blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Os excertos são da implementação, não uma nova API. Testes existentes não foram reexecutados neste ciclo.

## Recorte e animação
Folha 288×256, 4×2 slots de 72×128. Cada slot contém três colunas de 24px e quatro linhas de 32px na ordem up,right,down,left. Fórmula x=(slot%4)*72+frame*24; y=floor(slot/4)*128+directionIndex*32. Exemplo slot 7, left, frame 2: x=264,y=224,w=24,h=32. Total 96 recortes. Frame animado [0,1,2,1] com fase global floor(time/frameMs)%4. Sprite inferior central: x=(tileX+.5)*size-12*size/16; y=(tileY+1)*size-32*size/16. Não confundir resolução da folha com tile lógico. Sem gráfico resolvido, renderizador usa marcador.

## Referência de implementação

### charsetFrame
```js
function charsetFrame(slot,direction='down',frame=1){
 if(!Number.isInteger(slot)||slot<0||slot>7||!DIRECTIONS.includes(direction)||!Number.isInteger(frame)||frame<0||frame>2)throw Error('Quadro de charset inválido.');
 return {x:slot%4*72+frame*24,y:Math.floor(slot/4)*128+DIRECTIONS.indexOf(direction)*32,w:24,h:32}
}
```

### paintEventSprite
```js
function paintEventSprite(e,x,y,direction,walking,time){const g=eventGraphic(e);if(!g)return false;const frame=g.animateIdle||walking?[0,1,2,1][Math.floor(time/g.frameMs)%4]:g.frame;return charsetCanvas(ctx,charsetOf(g.charset),g.slot,direction,frame,(x+.5)*size-12*size/16,(y+1)*size-32*size/16,24*size/16,32*size/16)}
```
