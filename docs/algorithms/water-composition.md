# Referência algorítmica — v0.3.4

Fonte: index.html, blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Os excertos são da implementação, não uma nova API. Testes existentes não foram reexecutados neste ciclo.

## Água
A1=0, A2=3, B=120. Fase [0,1,2,1], padrão 220 ms. C=123–125 com animação vertical de quatro frames a 180 ms; conta como água rasa se animado. raw não conta como água. Vizinhos podem pertencer a outro atlas: waterDepth resolve profundidade, não igualdade de ID. Para cada quadrante, cardinais ausentes escolhem linha 0; vertical presente e horizontal ausente linha 1; inverso linha 2; ambos presentes sem diagonal linha 3; interior linha 4 (rasa) ou 7 (profunda). Transições sobrescrevem seleção: rasa com ambos cardinais profundos linha 5; profunda com ambos rasos e diagonal não profunda linha 6. Coluna A2 desloca 3 apenas nos padrões de borda. Exemplo A1 isolada em t=0: quatro quadrantes do tile 0; interior raso: 120; interior profundo: 210. Não equivale a certificação pixel a pixel com engine original.

## Referência de implementação

### nativeWaterQuarterSources
```js
function nativeWaterQuarterSources(s,anchor,neighbors,time=0){
 const kind=s.tiles[anchor]?.autotile?.waterType||nativeWaterTypes.get(anchor),deep=kind==='deep',frame=[0,1,2,1][Math.floor(time/(s.tiles[anchor]?.autotile?.frameMs||220))%4];
 const aX=kind==='a2'?3:0;
 return nativeQuadKeys.map(([v,h,d],q)=>{
  const a=!!neighbors[v],b=!!neighbors[h],diag=!!neighbors[d];let x=frame,y=deep?7:4;
  // A patterns: both edges, vertical edge, horizontal edge, concave corner.
  if(!a&&!b){x=aX+frame;y=0}else if(a&&!b){x=aX+frame;y=1}else if(!a&&b){x=aX+frame;y=2}else if(!diag){x=aX+frame;y=3}
  // B patterns: corner of the other depth, only where neighboring water changes depth.
  const dv=neighbors.depth?.[v],dh=neighbors.depth?.[h],dd=neighbors.depth?.[d];
  if(!deep&&dv==='deep'&&dh==='deep'){x=frame;y=5}
  if(deep&&dv==='shallow'&&dh==='shallow'&&dd!=='deep'){x=frame;y=6}
  return{tile:y*s.columns+x,q};
 });
}
```

### waterDepth
```js
function waterDepth(r,lookup=setof){
 if(!r||r.raw)return null;const s=lookup(r.set),t=s?.tiles[r.tile];if(!s||!t)return null;
 if(t.autotile?.kind==='rm2003-water')return t.autotile.waterType==='deep'?'deep':'shallow';
 if(isNativeChipset(s)&&nativeCAnchors.includes(r.tile)&&t.animation)return 'shallow';
 return null;
}
// Block D: a preview, parent and inner-corner tile above the 3x3 edge matrix.
```
