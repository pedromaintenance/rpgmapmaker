# Arquitetura e manutenção

Aplicação estática em index.html, HTML/CSS/JavaScript, Canvas 2D, sem backend obrigatório. GitHub Pages serve o editor; o processamento de assets ocorre no navegador. Não há gerador de mapas interno.

## Módulos lógicos no arquivo
- Modelo: fresh, layer, validate, tileRef; projeto e referências estáveis.
- Edição: flood, selectRectangle, putStamp, snapshot; operações e histórico.
- Terrenos: configureNative, quarterSources, nativeWaterQuarterSources, tileNeighbors.
- Importação/exportação: exportData, compactLayout, normalizeLayout, prepareImport, resolveBankForMap, externalContext.
- Charsets: charsetFrame, checkCharset, charsetBank, allCharsets, charsetCanvas.
- Eventos: eventClick, editorKeydown, beginEventDrag, finishEventDrag, validateEventVisual.
- Simulação: moveCandidate, advancePreview, eventPositions, paintEventSprite. Estado temporário previewStates separado das âncoras.

## Persistência
IndexedDB: projeto rpg-map-maker, store projects, chave current; banco de charsets rpg-map-maker-charset-library, store charsets, keyPath id. Banco de tilesets separado do projeto, acessado por libraryAll e operações de biblioteca. O projeto completo pode carregar imagens próprias; allCharsets prioriza o banco local, exceto quando a entrada local não tem imagem e o projeto tem. Importação de layout resolve tilesets por ID e protege identidade/grade. Não há sincronização entre perfis ou dispositivos.

## Manutenção
Antes de editar, leia o contrato e os testes. Preserve IDs, formatos v1 e comportamento de importação legado. Mudanças incompatíveis exigem migração explícita. Não inclua RTP ou bancos privados no Git.
Execute node tests/core.test.cjs na raiz. A suíte usa Node VM com DOM simulado; não substitui teste real no navegador. Revise o checklist manual, atualize README/roadmap e só então publique alterações funcionais. Este ciclo não altera index.html nem testes.

## Limites conhecidos
Não há importador LCF, runtime completo, pathfinding, geração procedural interna ou sincronização remota. A prévia não executa triggers. Compatibilidade pixel a pixel de todos os chipsets de terceiros não está certificada. Rotas visuais e profundidade em relação à cobertura permanecem no roadmap.

## Referência aprofundada D2.1
- [Arquitetura e ciclo de vida](architecture/overview.md)
- [Modelo de dados](architecture/data-model.md)
- [Estado do editor](architecture/editor-state.md)
- [Histórico](architecture/history.md)
- [Persistência](architecture/persistence.md)
- [Renderização](architecture/rendering.md)
- [Resolução de recursos](architecture/asset-resolution.md)
