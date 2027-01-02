# Resolução de recursos

## Tilesets
Layout compacto: resolveBankForMap coleta IDs da legenda e cells, consulta banco, verifica identidade e incorpora atlas necessários ao contexto; normalizeLayout resolve referências. Projeto completo: metadados próprios são preservados; imagens ausentes podem ser recuperadas de atlas compatíveis por ID, source e geometria (prepareImport). Demo pode ser regenerado. Ausência de imagem não equivale a referência inválida.

## Charsets
allCharsets combina banco local e charsets do projeto por ID. Banco tem precedência, exceto se não possuir imagem e a entrada do projeto possuir. usedCharsets seleciona apenas IDs usados em graphic.charset e disponíveis; exportação sem embed remove imagens. Layout não incorpora folhas; contexto exporta metadados sem imagens. Validação de graphic não garante que o ID exista.

## Identidade
Não resolver por nome, ordem de lista ou aparência. Preservar ID e geometria em reimportações. Conflitos devem ser diagnosticados, não mascarados por substituição arbitrária. A precedência de metadados de tilesets e charsets não é idêntica.

## Diagnóstico
Tile magenta: conferir imagem e carregamento. Evento sem sprite: conferir charset, slot e imagem. Layout rejeitado: conferir IDs da legenda, banco e índices. Projeto aberto sem atlas gráfico: religar recurso compatível. Ver LIMITACOES e INTEROPERABILIDADE.
