# Referência algorítmica — v0.3.4

Fonte: index.html, blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Os excertos são da implementação, não uma nova API. Testes existentes não foram reexecutados neste ciclo.

## Bloco D
Grade nativa 30×16, tiles 16×16, margem e espaçamento zero. Âncoras físicas: 240,243,360,363,6,9,126,129,246,249,366,369. Para cada quadrante, dois vizinhos cardinais determinam bordas; ambos presentes e diagonal ausente selecionam canto côncavo (2,0). O quadrante mantém seu índice 0–3. 256 máscaras resultam em 47 composições distintas para bloco nativo. Fora do mapa, vizinho nativo é a própria referência; genérico é null. No genérico isolado, usar quatro quadrantes da âncora. Exemplo âncora 240, todos vizinhos presentes: quatro quadrantes do tile 301; nenhum vizinho: tiles 270,272,330,332. Não confundir índice físico com ID LCF.

## Continuidade
pixelParents compara pixels RGBA, zerando RGB quando alpha zero. Para cada grupo compara tile id+1 com preview e centro id+61 de outros grupos; ignora coincidência com próprio grupo. isNativeChild percorre relações transitivas com conjunto de visitados. Continuidade é direcional: filho adjacente pode conectar ao pai atual; inverso não é garantido. Falha de leitura de pixels impede inferência confiável.

## Referência de implementação

### quarterSources
```js
function quarterSources(set,anchor,neighbors){
  const ax=anchor%set.columns,ay=Math.floor(anchor/set.columns);
  const tile=(x,y)=>(ay+y)*set.columns+ax+x;
  const {n,e,s,w,ne,se,sw,nw}=neighbors;
  if(!n&&!e&&!s&&!w&&!isNativeChipset(set))return [0,1,2,3].map(q=>({tile:anchor,q}));
  return [
    {tile:n&&w&&!nw?tile(2,0):tile(w?1:0,n?2:1),q:0},
    {tile:n&&e&&!ne?tile(2,0):tile(e?1:2,n?2:1),q:1},
    {tile:s&&w&&!sw?tile(2,0):tile(w?1:0,s?2:3),q:2},
    {tile:s&&e&&!se?tile(2,0):tile(e?1:2,s?2:3),q:3}
  ];
}
```

### tileNeighbors
```js
function tileNeighbors(l,i,r,w,h,lookup=setof){
 const x=i%w,y=Math.floor(i/w),s=lookup(r.set),auto=s?.tiles[r.tile]?.autotile,native=isNativeChipset(s),water=auto?.kind==='rm2003-water';
 const offsets={n:[0,-1],e:[1,0],s:[0,1],w:[-1,0],ne:[1,-1],se:[1,1],sw:[-1,1],nw:[-1,-1]},out={},depth={};
 for(const [key,[dx,dy]] of Object.entries(offsets)){
  const outside=x+dx<0||x+dx>=w||y+dy<0||y+dy>=h;
  const adj=outside?(native?r:null):l.cells[(y+dy)*w+x+dx];
  if(water){depth[key]=waterDepth(adj,lookup);out[key]=!!depth[key]}
  else out[key]=equal(adj,r)||!!(native&&adj&&!adj.raw&&adj.set===r.set&&s.tiles[adj.tile]?.autotile?.kind==='rm2003-d'&&isNativeChild(s,adj.tile,r.tile));
 }
 if(water)out.depth=depth;return out;
}
```

### pixelParents
```js
function pixelParents(s,im){
 const c=document.createElement('canvas');c.width=480;c.height=256;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);
 const fingerprint=id=>{const data=g.getImageData(id%30*16,Math.floor(id/30)*16,16,16).data;let key='';for(let i=0;i<data.length;i+=4)key+=String.fromCharCode(data[i+3]?data[i]:0,data[i+3]?data[i+1]:0,data[i+3]?data[i+2]:0,data[i+3]);return key};
 const groups=nativeDAnchors.map(id=>({id,preview:fingerprint(id),center:fingerprint(id+61),parent:fingerprint(id+1)})),out={};
 for(const a of groups){if(a.parent===a.preview||a.parent===a.center)continue;const parents=groups.filter(b=>b.id!==a.id&&(a.parent===b.preview||a.parent===b.center)).map(b=>b.id);if(parents.length)out[a.id]=parents}
 return out;
}
```

### isNativeChild
```js
function isNativeChild(s,child,parent){
 const parents=s.nativeAutotiles?.parents||{},seen=new Set(),todo=[child];
 while(todo.length){const id=todo.pop();if(seen.has(id))continue;seen.add(id);const next=parents[id];if(!Array.isArray(next))continue;if(next.includes(parent))return true;todo.push(...next.filter(Number.isInteger))}
 return false;
}
```
