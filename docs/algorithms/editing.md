# Referência algorítmica — v0.3.4

Fonte: index.html, blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Os excertos são da implementação, não uma nova API. Testes existentes não foram reexecutados neste ciclo.

## Preenchimento e carimbos
Flood usa fila com cursor, quatro vizinhos, marca ao inserir e termina quando fila esgota. Igualdade considera referência e raw; substituição igual não faz nada. Complexidade O(width*height) tempo e espaço no pior caso. Exemplo grade 3×3 com linhas AA B / A BB / B AA: preencher (0,0) altera somente três A conectados. Carimbo seleciona retângulo inclusivo, row-major; pincel aplica fragmentos raw e recorta fora do mapa via put. Linha usa Bresenham inteiro, incluindo extremidades. Retângulo repete carimbo modularmente a partir do canto mínimo. Snapshot por gesto, não por célula. Não há flood diagonal.

## Referência de implementação

### flood
```js
function flood(cells,w,h,p,value){let i=p.y*w+p.x,old=cells[i];if(equal(old,value))return;let q=[i];cells[i]=value;for(let k=0;k<q.length;k++){let j=q[k],x=j%w,y=Math.floor(j/w);for(let n of [x>0?j-1:-1,x<w-1?j+1:-1,y>0?j-w:-1,y<h-1?j+w:-1])if(n>=0&&equal(cells[n],old)){cells[n]=value;q.push(n)}}}
```

### equal
```js
function equal(a,b){return a===b||!!a&&!!b&&a.set===b.set&&a.tile===b.tile&&!!a.raw===!!b.raw}
```

### selectRectangle
```js
function selectRectangle(a,b,s){let ax=a%s.columns,ay=Math.floor(a/s.columns),bx=b%s.columns,by=Math.floor(b/s.columns),x=Math.min(ax,bx),y=Math.min(ay,by),w=Math.abs(ax-bx)+1,h=Math.abs(ay-by)+1;selected=y*s.columns+x;selection=[];for(let j=0;j<h;j++)for(let i=0;i<w;i++)selection.push((y+j)*s.columns+x+i);stamp=selection.length>1?{w,h,ids:[...selection]}:null}
```

### putStamp
```js
function putStamp(p,value){if(tool==='brush'&&stamp&&value){for(let j=0;j<stamp.h;j++)for(let i=0;i<stamp.w;i++)put({x:p.x+i,y:p.y+j},tileRef(activeSet,stamp.ids[j*stamp.w+i],true))}else put(p,value)}
```

### line
```js
function line(a,b,value){let dx=Math.abs(b.x-a.x),sx=a.x<b.x?1:-1,dy=-Math.abs(b.y-a.y),sy=a.y<b.y?1:-1,err=dx+dy,x=a.x,y=a.y;while(true){putStamp({x,y},value);if(x===b.x&&y===b.y)break;let e=2*err;if(e>=dy){err+=dy;x+=sx}if(e<=dx){err+=dx;y+=sy}}}
canvas.onpointerdown=e=>{if(e.button!==0)return;if(previewMovement)togglePreview(false);let p=point(e);if(!valid(p))return;if(tool==='event'){if(eventDrag)return;canvas.focus({preventScroll:true});beginEventDrag(p,e.pointerId);canvas.setPointerCapture(e.pointerId);canvas.style.cursor=eventDrag.id?'grabbing':'crosshair';return}if(tool==='pick'){for(let i=project.layers.length-1;i>=0;i--){let r=project.layers[i].cells[p.y*project.width+p.x];if(r&&project.layers[i].visible){activeSet=r.set;selectSingle(r.tile);rawMode=!!r.raw;$('rawPaint').checked=rawMode;activeLayer=i;refresh();break}}return}if(!project.layers[activeLayer].visible){message('Ative a visibilidade da camada antes de pintar.');return}if(tool!=='erase'&&!ref())return;snapshot();if(tool==='fill'){flood(project.layers[activeLayer].cells,project.width,project.height,p,ref());draw();return}canvas.setPointerCapture(e.pointerId);stroke=true;start=lastCell=p;if(tool!=='rect')putStamp(p,tool==='erase'?null:ref());draw()};
canvas.onpointermove=e=>{let p=point(e);$('coords').textContent=valid(p)?'X '+p.x+' / Y '+p.y:'—';if(updateEventDrag(p,e.pointerId)){draw();return}if(!stroke||!valid(p))return;if(tool!=='rect')line(lastCell,p,tool==='erase'?null:ref());lastCell=p;draw()};
```

### endStroke
```js
function endStroke(){if(!stroke)return;if(tool==='rect'&&start&&lastCell){for(let y=Math.min(start.y,lastCell.y);y<=Math.max(start.y,lastCell.y);y++)for(let x=Math.min(start.x,lastCell.x);x<=Math.max(start.x,lastCell.x);x++)put({x,y},stamp?tileRef(activeSet,stamp.ids[((y-Math.min(start.y,lastCell.y))%stamp.h)*stamp.w+(x-Math.min(start.x,lastCell.x))%stamp.w],true):ref())}stroke=false;start=lastCell=null;draw()}
canvas.onpointerup=e=>{if(!finishEventDrag(point(e),e.pointerId))endStroke()};
canvas.onpointercancel=e=>{if(!finishEventDrag(eventDrag?.origin,e.pointerId,true))endStroke()};
canvas.onlostpointercapture=e=>{if(!finishEventDrag(eventDrag?.origin,e.pointerId,true))endStroke()};
```
