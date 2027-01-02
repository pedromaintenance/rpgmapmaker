# Tilesets: importar, configurar e reutilizar
Baseline v0.3.4. Use imagens próprias ou autorizadas. Em Tilesets > + Importar imagem, escolha arquivo de até 20 MiB. Se a mesma imagem já estiver no banco, o editor oferece reutilizar sua configuração.
## Recorte
| Perfil | Tamanho inicial |
|---|---|
| Grade genérica / Tiled | 16 px |
| RPG Maker 2000/2003 | 16 px |
| RPG Maker XP/VX/Ace | 32 px |
| RPG Maker MV/MZ | 48 px |
São presets de recorte bruto, não conversores universais de autotiles. Informe largura/altura reais, margem externa e espaçamento entre tiles. Colunas = floor((largura da imagem - 2*margem + espaçamento)/(largura do tile + espaçamento)); linhas análogas. Limite de 4096 tiles. Sobras são descartadas pelo recorte. Exemplo: 480×256, 16×16, margem e espaçamento zero → 30×16 = 480 tiles.
## Catalogação
Selecione tile; informe nome, tags separadas por vírgula, colisão e aplique propriedades. Todos os tiles novos começam sem colisão. Tags em lote permite adicionar, remover ou substituir tags e manter, bloquear ou liberar colisão. Sugestão de vocabulário: ambiente:interior, material:madeira, função:piso, função:parede. São convenções livres, não campos especiais.
Atlas mostra grade; Catálogo permite busca; Terrenos filtra autotiles e animações, excluindo tag literal não pintar. Selecionar filtrados e Tile único ajudam na edição em lote.
## Reutilização
Salvar na biblioteca guarda configuração local. Banco de Tilesets permite recuperar recursos. Exportar tileset inclui imagem e metadados; exportar somente metadados não inclui imagem. Religar deve usar imagem original e geometria compatível; não trocar atlas arbitrariamente, pois índices são referências. Exporte backups antes de alterações em massa. Banco privado Google Apps é futuro.
## Exercício
Importe imagem autorizada, confira grade, classifique piso e parede, marque parede sólida, salve biblioteca, exporte pacote. Reabra e confira IDs, tags e colisão. Exercício ainda não executado nesta revisão.
