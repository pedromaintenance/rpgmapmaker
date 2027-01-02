# Inventário funcional e rastreabilidade — D1.2

Fonte: index.html blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d; tests/core.test.cjs blob a34a7891470060dd8744f3bdc56da830fac97c11. Cobertura abaixo identificada por leitura estática, não execução. Teste lógico não implica cobertura de UI.

| ID | Capacidade | Funções principais | Referência | Evidência de teste existente |
|---|---|---|---|---|
| F01 | Criar grade e camadas | fresh, layer, moveLayer | USUARIO, ARQUITETURA | dimensões; edição de camadas manual |
| F02 | Pintura e preenchimento | put, flood, line, endStroke | USUARIO | flood; demais manual |
| F03 | Seleção e carimbo | selectRectangle, putStamp | USUARIO | seleção e aplicação |
| F04 | Histórico | snapshot, restore | ARQUITETURA | contagem snapshots em eventos; restauração manual |
| F05 | Atlas e metadados | renderTile, configureNative | USUARIO | tags, colisão, animação em round-trip |
| F06 | Terreno D | quarterSources, tileNeighbors | INTEROPERABILIDADE | 256 vizinhanças, 47 formas |
| F07 | Água e animações | nativeWaterQuarterSources, waterDepth, paintTile | INTEROPERABILIDADE | 47 costas, profundidade, fases, C |
| F08 | Fragmento bruto | tileRef, paintTile | INTEROPERABILIDADE | referências raw e round-trip |
| F09 | Banco tilesets | bankPackage, parseBank, planBankMerge | USUARIO | identidade, duplicatas, pacotes |
| F10 | Persistência tilesets | libraryDB, bankPutAll, autoBank | ARQUITETURA | lógica de banco; IndexedDB real manual |
| F11 | Projeto local | database, localSave, localLoad | USUARIO | persistência real manual |
| F12 | Projeto JSON | validate, exportData, prepareImport | INTEROPERABILIDADE | validação e restauração de imagem |
| F13 | Layout compacto | normalizeLayout, compactLayout | INTEROPERABILIDADE | round-trip, tokens inválidos, limites |
| F14 | Contexto IA | externalContext, resolveBankForMap | IA | catálogo sem imagens e resolução |
| F15 | Criar/selecionar evento | eventClick, openSelectedEvent, editorKeydown | USUARIO | clique, duplo clique, Enter |
| F16 | Arrastar evento | beginEventDrag, finishEventDrag | USUARIO | ocupado, cancelamento, limites, ID |
| F17 | Duplicar evento | copySelectedEvent, pasteSelectedEvent | USUARIO | cópia profunda, IDs, atalhos |
| F18 | Ativação declarativa | validate, normalizeLayout | INTEROPERABILIDADE | três triggers e legado |
| F19 | Charset e banco | charsetFrame, checkCharset, charsetBank | USUARIO | 96 recortes, pacote, duplicatas |
| F20 | Importar PNG charset | importCharsetImage, charsetCanvas | USUARIO | importação visual em lote manual |
| F21 | Gráfico de evento | validateEventVisual, paintEventSprite | INTEROPERABILIDADE | validação, exportação; pixels manual |
| F22 | Movimento NPC | moveCandidate, advancePreview | INTEROPERABILIDADE | rota, colisão, through, âncora |
| F23 | Prévia e ordenação | eventPositions, togglePreview | ARQUITETURA | lógica de movimento; animação visual manual |
| F24 | Renderização e filtros | draw, drawAtlas, filteredTiles | ARQUITETURA | inspeção visual manual |

Referências de documentos acima são arquivos .md em docs/. O teste opcional com banco fornecido depende de argumento externo; não é garantia de cobertura dos bancos privados. A matriz é inventário por capacidade, não contagem de botões. Próxima etapa: especificar dependências, invariantes e casos de erro por domínio.
