# Protocolo para IA

Objetivo: produzir mapas utilizáveis sem inventar assets nem alterar o editor.

## Entrada
Solicite catálogo exportado sem imagens, dimensões, finalidade, entradas/saídas, estilo e requisitos de eventos. Se for revisar mapa existente, solicite seu JSON. Para validar aparência real, solicite imagens autorizadas ou captura; metadados não garantem aparência. Nunca presuma que nomes de atlas sejam IDs.

## Produção
1. Identifique tiles por tags e IDs reais; declare ambiguidades.
2. Planeje terreno, circulação, objetos e cobertura em camadas.
3. Use âncoras inteligentes para terrenos conectados; raw:true para fragmentos fixos.
4. Gere rpg-map-maker-layout v1, com legend, rows e events. Não incorpore imagens nem código executável.
5. Verifique dimensões, expansão de todas as linhas, referências, IDs únicos e coordenadas. Verifique rotas, colisões e acesso a entradas/saídas.
6. Entregue JSON importável e informe hipóteses e limitações. Não alegue teste no editor sem executá-lo.

## Prompt reutilizável
Produza somente JSON válido rpg-map-maker-layout v1 conforme o catálogo anexado. Use exclusivamente IDs e índices existentes. Respeite dimensões, ordem de camadas e coordenadas base zero. Cada linha deve expandir para width células. Use graphic e movement apenas com charsets e valores válidos. Não invente imagens, IDs ou comandos de runtime. Preserve acessibilidade e rotas. Se faltar recurso essencial, solicite esclarecimento antes de produzir.

## Integração
Para consumir mapas em jogos, leia INTEROPERABILIDADE.md. Use data como payload declarativo; defina contrato de ações no jogo. Não confunda evento de mapa com entidade persistente. Preserve IDs entre versões. Faça backup antes de substituir mapas em produção.
