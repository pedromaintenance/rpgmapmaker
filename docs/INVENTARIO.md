# Inventário técnico — revisão 01 / D1

Fonte: `index.html`, blob `03cdeabda77a0fcb267b2def92ff7faf46d8861d`. Inventário de 137 declarações de função nomeadas; callbacks anônimos não contabilizados. Linhas referem-se exclusivamente a este blob. Agrupamento editorial por responsabilidade predominante, não módulos físicos.

## Modelo e estado

| Função | Linha |
|---|---:|
| `demoImage` | 33 |
| `pattern` | 36 |
| `demoSet` | 50 |
| `layer` | 51 |
| `fresh` | 52 |
| `setof` | 146 |
| `meta` | 147 |
| `loadImages` | 149 |
| `snapshot` | 150 |
| `historyButtons` | 151 |
| `restore` | 152 |
| `message` | 153 |

## Charsets e NPCs

| Função | Linha |
|---|---:|
| `charsetFrame` | 66 |
| `checkCharset` | 70 |
| `charsetBank` | 73 |
| `parseCharsetBank` | 74 |
| `allCharsets` | 75 |
| `charsetOf` | 76 |
| `charsetDB` | 77 |
| `charsetOp` | 78 |
| `refreshCharsets` | 79 |
| `charsetStatus` | 80 |
| `importCharsetImage` | 81 |
| `charsetCanvas` | 89 |
| `renderCharsetBank` | 93 |
| `eventGraphic` | 108 |
| `validateEventVisual` | 109 |
| `moveCandidate` | 114 |
| `advancePreview` | 121 |
| `resetPreview` | 128 |
| `togglePreview` | 129 |
| `eventPositions` | 131 |
| `paintEventSprite` | 135 |
| `usedCharsets` | 136 |
| `eventGraphicFields` | 137 |
| `updateEventPreview` | 142 |
| `initEventGraphic` | 143 |
| `readEventVisual` | 144 |

## Terrenos e desenho

| Função | Linha |
|---|---:|
| `isNativeChipset` | 159 |
| `nativeBlockLabel` | 160 |
| `pixelParents` | 161 |
| `configureNative` | 168 |
| `nativeWaterQuarterSources` | 180 |
| `isNativeChild` | 194 |
| `waterDepth` | 199 |
| `quarterSources` | 206 |
| `tileNeighbors` | 218 |
| `validAuto` | 229 |
| `paintQuarter` | 230 |
| `paintComposed` | 231 |
| `paintTile` | 237 |
| `draw` | 238 |
| `drawEventMarker` | 241 |

## Paleta e interface

| Função | Linha |
|---|---:|
| `ref` | 242 |
| `tileRef` | 243 |
| `selectSingle` | 244 |
| `selectRectangle` | 245 |
| `filteredTiles` | 246 |
| `atlasPoint` | 247 |
| `drawAtlas` | 248 |
| `selectionLabel` | 249 |
| `renderPalette` | 250 |
| `renderTile` | 251 |
| `renderLayers` | 252 |
| `renderEvents` | 253 |
| `renderSetSelector` | 254 |
| `refresh` | 255 |
| `point` | 256 |
| `valid` | 257 |

## Eventos e edição

| Função | Linha |
|---|---:|
| `eventAt` | 258 |
| `selectedEvent` | 259 |
| `renderEventStatus` | 260 |
| `selectEventTile` | 261 |
| `openSelectedEvent` | 262 |
| `eventClick` | 263 |
| `copySelectedEvent` | 264 |
| `pasteSelectedEvent` | 265 |
| `moveEvent` | 266 |
| `beginEventDrag` | 267 |
| `updateEventDrag` | 268 |
| `finishEventDrag` | 269 |
| `equal` | 271 |
| `flood` | 272 |
| `put` | 273 |
| `putStamp` | 274 |
| `line` | 275 |
| `endStroke` | 278 |
| `dialog` | 282 |
| `eventDialog` | 283 |
| `getFileData` | 296 |
| `decodeImage` | 297 |
| `viewMode` | 302 |
| `endAtlas` | 306 |
| `saveJSON` | 315 |

## Banco de tilesets

| Função | Linha |
|---|---:|
| `tilesetPackage` | 317 |
| `parseTilesetPackage` | 324 |
| `sameTilesetGeometry` | 328 |
| `checkTilesetIdentity` | 331 |
| `tilesetMatch` | 334 |
| `exportTilesetFile` | 335 |
| `verifyTilesetImage` | 340 |
| `mergeTilesetIntoProject` | 345 |
| `libraryDB` | 351 |
| `libraryOp` | 354 |
| `upgradeNative` | 359 |
| `bankPackage` | 366 |
| `parseBank` | 371 |
| `parseBankInput` | 375 |
| `queueBank` | 376 |
| `bankPutAll` | 377 |
| `autoBank` | 386 |
| `useBankSet` | 391 |
| `planBankMerge` | 397 |
| `importBankEntries` | 403 |
| `requestBankPersistence` | 415 |
| `libraryNotice` | 424 |
| `persistTileset` | 425 |
| `renderLibrary` | 430 |
| `refreshLibrary` | 447 |
| `openTilesetLibrary` | 448 |

## Projeto e interoperabilidade

| Função | Linha |
|---|---:|
| `moveLayer` | 462 |
| `setTool` | 464 |
| `editorKeydown` | 469 |
| `validate` | 481 |
| `install` | 482 |
| `exportData` | 484 |
| `database` | 486 |
| `localSave` | 487 |
| `localLoad` | 489 |
| `layoutRef` | 502 |
| `normalizeLayout` | 508 |
| `compactLayout` | 559 |
| `token` | 561 |
| `externalContext` | 568 |
| `prepareImport` | 571 |
| `resolveBankForMap` | 579 |
| `applyExternal` | 592 |

## Persistência confirmada

| IndexedDB | Store | Chave |
|---|---|---|
| rpg-map-maker | projects | current |
| rpg-map-maker-tileset-library | tilesets | id |
| rpg-map-maker-charset-library | charsets | id |

Todas as bases na versão 1. O inventário não substitui a leitura das funções nem certifica seu comportamento.
