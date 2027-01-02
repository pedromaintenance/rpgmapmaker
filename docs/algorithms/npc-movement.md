# Referência algorítmica — v0.3.4

Fonte: index.html, blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Os excertos são da implementação, não uma nova API. Testes existentes não foram reexecutados neste ciclo.

## Movimento e colisão
Estado: x,y,direction,last,index,done,moved,fromX,fromY. Âncora permanece no evento. fixed não avança; wander sorteia uma das quatro direções sem tentar alternativas; route usa índice. Um passo por chamada elegível, sem compensação de tempo acumulado. Limites sempre valem; wander usa distância Manhattan <= radius; through ignora ocupação e colisão de todas as camadas, inclusive ocultas. Tentativa bloqueada atualiza direção e last, mas não índice. Rota não repetida marca done ao completar; loop reinicia índice, não posição. Exemplo rota right,left em (2,2) livre: (3,2),(2,2); bloqueio em (3,2) mantém índice zero. Ocupação é Set atualizado em ordem de eventos; sobreposição pode causar ambiguidade, não é simulação simultânea. Interpolação linear em min(250,stepMs), desenho ordenado por y visual. Não executa triggers nem pathfinding.

## Referência de implementação

### moveCandidate
```js
function moveCandidate(p,e,state,d,occupied){
 const delta={up:[0,-1],right:[1,0],down:[0,1],left:[-1,0]}[d],x=state.x+delta[0],y=state.y+delta[1],m=e.movement||DEFAULT_MOVEMENT;
 if(x<0||y<0||x>=p.width||y>=p.height)return null;
 if(m.type==='wander'&&Math.abs(x-e.x)+Math.abs(y-e.y)>m.radius)return null;
 if(!m.through&&(occupied.has(x+','+y)||p.layers.some(l=>l.cells[y*p.width+x]&&p.tilesets.find(s=>s.id===l.cells[y*p.width+x].set)?.tiles[l.cells[y*p.width+x].tile]?.collision)))return null;
 return {x,y}
}
```

### advancePreview
```js
function advancePreview(p,e,state,time,occupied,random=Math.random){
 const m=e.movement||DEFAULT_MOVEMENT;if(m.type==='fixed'||time-state.last<m.stepMs||state.done)return state;
 const d=m.type==='route'?m.route[state.index]:DIRECTIONS[Math.floor(random()*4)];if(!d)return state;
 const next=moveCandidate(p,e,state,d,occupied);let index=state.index,done=false;
 if(m.type==='route'&&next){index++;if(index>=m.route.length){if(m.loop)index=0;else{done=true;index=m.route.length-1}}}
 return {...state,...(next||{}),direction:d,last:time,index,done,moved:!!next,fromX:state.x,fromY:state.y}
}
```

### eventPositions
```js
function eventPositions(time){
 const occupancy=new Set(project.events.map(e=>{const s=previewStates.get(e.id)||e;return s.x+','+s.y}));
 return project.events.map(e=>{const g=eventGraphic(e);let s=previewStates.get(e.id)||{x:e.x,y:e.y,direction:g?.direction||'down',last:time,index:0,done:false,moved:false};if(previewMovement){occupancy.delete(s.x+','+s.y);s=advancePreview(project,e,s,time,occupancy);previewStates.set(e.id,s);occupancy.add(s.x+','+s.y)}else s={x:e.x,y:e.y,direction:g?.direction||'down',moved:false,last:time};let progress=previewMovement&&s.moved?Math.min(1,(time-s.last)/Math.min(250,(e.movement||DEFAULT_MOVEMENT).stepMs)):1;return {e,x:progress<1?s.fromX+(s.x-s.fromX)*progress:s.x,y:progress<1?s.fromY+(s.y-s.fromY)*progress:s.y,direction:s.direction,walking:progress<1}}).sort((a,b)=>a.y-b.y)
}
```
