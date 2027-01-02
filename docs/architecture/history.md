# Histórico de edição

snapshot(bankUndo=false) serializa o projeto sem imagens de tilesets e guarda pares ID/imagem separadamente. Limita undo a 24 entradas, descarta a mais antiga e limpa redo. Não é histórico por comando nem diff incremental; imagens de charsets presentes no projeto não recebem a mesma separação explícita.

restore(from,to) retira snapshot, guarda estado atual no destino, restaura JSON e imagens por ID, ajusta camada ativa, corrige atlas ativo ausente, seleciona tile zero, recarrega imagens e chama refresh. Se bankUndo estiver ativo, compara atlas anteriores e restaurados e agenda autoBank para atlas alterados com imagem.

## Exemplo
A → snapshot → B → snapshot → C. Undo restaura B e coloca C em redo; segundo undo restaura A. Nova edição a partir de A chama snapshot e invalida redo.

## Limites
Histórico não é backup persistente, não é transação conjunta com IndexedDB e não restaura integralmente estado de interface. Operações de banco podem ser assíncronas; desfazer não equivale a rollback de todos os bancos. install limpa histórico; applyExternal usa snapshot e permite desfazer importação. Testar limites e falhas de banco em D6.
