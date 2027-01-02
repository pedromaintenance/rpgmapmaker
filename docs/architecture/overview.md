# Arquitetura da baseline v0.3.4

Fonte: index.html blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Descrição lógica, não proposta de refatoração. Aplicação estática, DOM, Canvas 2D, IndexedDB. Não existe backend obrigatório.

## Dependências
```mermaid
flowchart TD
 UI[DOM e ponteiro] --> EDIT[Operações de edição]
 EDIT --> MODEL[project]
 EDIT --> HIST[Histórico]
 MODEL --> DRAW[Canvas]
 MODEL --> EXPORT[Exportação JSON]
 BANK[Bancos IndexedDB] --> RES[Resolução de recursos]
 RES --> MODEL
 MODEL --> SAVE[Salvamento local]
 PREVIEW[Estado temporário NPC] --> DRAW
 MODEL --> PREVIEW
```
O modelo é a fonte de verdade da autoria. O Canvas não é armazenamento. O banco não substitui automaticamente todos os metadados do projeto. O estado de prévia não é gameplay.

## Fronteiras
| Domínio | Entrada | Saída | Dependência |
|---|---|---|---|
| Edição | ponteiro, teclado, formulários | mutações project | seleção, histórico |
| Modelo | projeto validado | células e eventos | IDs de recursos |
| Renderização | project, imagens, tempo | pixels | metadados, vizinhança |
| Prévia | eventos, tempo, ocupação | posições temporárias | colisões, limites |
| Persistência | projeto ou recurso | transação IndexedDB | origem do navegador |
| Interoperabilidade | JSON externo | projeto normalizado | validadores e banco |

## Ciclo de vida
Inicialização: fresh cria mapa 32×24, unidade lógica 16px, atlas demo e três camadas. loadImages e refresh desenham; localLoad solicita restauração se houver projeto salvo; refreshCharsets e refreshLibrary carregam bancos assincronamente. Timer de 110 ms redesenha quando há movimento, animação parada ou tile animado visível e atualiza prévia do diálogo.
Importação externa: aguardar bankQueue → ler banco (fallback vazio em falha) → resolveBankForMap → prepareImport/validate → confirmação → snapshot → substituir project → recuperar demo → ajustar seleção → loadImages → refresh. Cancelamento antes do snapshot não substitui projeto. A falta de imagem pode ser aceita e sinalizada.
Restauração local: install valida, substitui projeto e limpa undo/redo. Diferente da importação externa, não preserva histórico.
Exportação: exportData clona projeto, normaliza trigger, remove imagens se solicitado e inclui charsets usados disponíveis. compactLayout produz referências e RLE sem imagens. externalContext fornece metadados e exemplo.

## Navegação
[data model](data-model.md) · [estado](editor-state.md) · [histórico](history.md) · [persistência](persistence.md) · [renderização](rendering.md) · [resolução](asset-resolution.md)
