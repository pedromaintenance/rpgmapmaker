# Contexto para geração externa

Fonte: externalContext e FORMAT_GUIDE. Formato de saída, não um mapa importável.

| Campo | Tipo | Conteúdo |
|---|---|---|
| format | string | rpg-map-maker-context |
| version | inteiro | 1 |
| instructions | string | guia textual de geração |
| dimensions | objeto | width,height,tileWidth,tileHeight do projeto |
| tilesets | array | atlas do projeto sem image |
| charsets | array | união de banco local e projeto sem image |
| example | objeto | layout vazio 4×4, uma camada, quatro linhas .*4 |

Não inclui automaticamente todos os tilesets do banco. Para disponibilizar atlas adicionais, carregá-los no projeto antes de exportar contexto. allCharsets prioriza banco salvo, exceto se faltar imagem e projeto tiver imagem. O contexto não é backup gráfico. Não inventar IDs ou tiles; usar metadados de colisão, tags e autotile. A geração externa deve produzir layout, não devolver o contexto modificado.
