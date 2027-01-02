# Escolher o formato de exportação
| Objetivo | Formato | Imagens |
|---|---|---|
| Arquivar mapa editável | rpg-map-maker | opcionais; habilitar inclusão |
| Compartilhar layout | rpg-map-maker-layout | não |
| Transferir atlas | rpg-map-maker-tileset | sim |
| Transferir biblioteca de atlas | rpg-map-maker-tileset-bank | sim |
| Transferir biblioteca de personagens | rpg-map-maker-charset-bank | sim |
| Orientar IA externa | rpg-map-maker-context | não |
Todos usam versão 1. Consulte [contratos](../contracts/README.md).
## Fluxos
Exportar JSON salva projeto completo; incluir imagens preserva apenas imagens disponíveis e charsets usados. Exportar apenas o mapa gera layout compacto. Exportar catálogo para geração externa inclui atlas do projeto e charsets disponíveis, não necessariamente todo o banco de tilesets. Para catálogo integral do banco, use Exportar catálogo p/ ChatGPT no Banco de Tilesets. Catálogo não é mapa importável.
Abrir JSON ou Colar JSON do mapa: selecione projeto completo ou layout; confira confirmação de substituição. Layout resolve referências do banco local. Projeto sem imagem pode recuperar imagem compatível; atlas demo é regenerado no fluxo externo. Se faltar imagem, use Religar com original. Não invente IDs nem altere geometria para silenciar erro. Exportação/reimportação pode normalizar dados, compare significado, não bytes.
## Limites
Pacote individual até 40 MiB, banco de tilesets até 256 MiB no fluxo UI, até 2000 recursos por banco importado. Projeto até 100 atlas. Imagens base64 aumentam tamanho. Preserve arquivos originais. Não publique JSON com imagens privadas.
