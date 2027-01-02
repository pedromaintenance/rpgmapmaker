# Estado do editor

Fonte: declarações globais, refresh, eventPositions, install, snapshot.

| Estado | Responsabilidade | Persistência |
|---|---|---|
| project | mapa e recursos associados | JSON e salvamento explícito |
| activeLayer, activeSet, selected | seleção de edição | sessão |
| tool, size, smartView, rawMode, atlasView | ferramentas e visualização | sessão |
| selection, stamp, atlasStart, atlasEnd | seleção e carimbo | sessão |
| stroke, start, lastCell | gesto de pintura | sessão |
| eventDrag, eventSelection, lastEventClick | gesto e seleção de evento | sessão |
| eventClipboard | cópia de evento | sessão; não integra JSON |
| undo, redo | snapshots | sessão |
| images, composedCache, charsetImages | caches gráficos | derivados |
| libraryItems, charsetItems | espelhos dos bancos | memória; bancos persistentes separados |
| bankQueue | serialização de operações de tilesets | sessão |
| previewMovement, previewStates | simulação temporária | nunca gravar posições no projeto |

refresh interrompe prévia, limpa estados de prévia, arraste, seleção de evento e último clique; atualiza seletores, paleta, tile, camadas, eventos, histórico e Canvas. Não limpa clipboard nem histórico. install limpa histórico explicitamente. loadImages invalida caches de tiles e protege callback de imagem obsoleta por identidade do objeto.

## Regras de manutenção
Não guardar coordenadas interpoladas no evento. Não exportar seleção, zoom ou histórico como contrato de mapa. Alterações de interface não devem mudar IDs. Ao substituir projeto, ajustar seleção e invalidar caches. Não presumir que refresh seja operação puramente visual: ele também reinicializa estados temporários.
