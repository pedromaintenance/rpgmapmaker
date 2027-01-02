# Persistência e recuperação

| Base v1 | Store | Chave | Conteúdo |
|---|---|---|---|
| rpg-map-maker | projects | current | projeto exportData(true) |
| rpg-map-maker-tileset-library | tilesets | id | atlas e imagem |
| rpg-map-maker-charset-library | charsets | id | folha e metadados |

localSave grava explicitamente o projeto atual; não há histórico persistente nem sincronização remota. localLoad lê current, pede confirmação e chama install. Falha de abertura é capturada silenciosamente no caminho localLoad; não interpretar ausência de mensagem como confirmação de recuperação.

libraryOp abre transação, resolve após oncomplete e rejeita em abort/error. bankPutAll usa uma transação readwrite para lote de tilesets; tenta abortar em exceção. autoBank cria pacote, enfileira verificação de identidade e gravação, atualiza biblioteca e comunica resultado. charsetOp usa transação própria e resolve após conclusão. Não há atomicidade entre as três bases.

## Recuperação
Exportar projeto com imagens, banco tilesets e banco charsets. Em outro perfil/origem, restaurar bancos e abrir projeto; verificar IDs e imagens. Layout compacto sozinho não restaura assets. Quota, limpeza de site e bloqueio de banco são riscos. Não apagar banco para resolver conflito sem exportação prévia.

## Testes necessários
Falha de quota, transação abortada, origem nova, restauração cancelada, banco indisponível, concorrência de abas e importação após gravação pendente. Não certificados neste ciclo.
