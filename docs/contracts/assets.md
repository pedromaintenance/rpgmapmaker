# Recursos gráficos e bancos

Fonte: validate, validAuto, configureNative, tilesetPackage, verifyTilesetImage, checkCharset, parseBank, parseCharsetBank.

## Tileset
| Campo | Tipo | Regra |
|---|---|---|
| id,name,source | string | R; id único no projeto; pacote exige id trim não vazio |
| columns,rows | inteiro | R: 1–4096; produto até 4096 |
| tileWidth,tileHeight | inteiro | R: 1–256 |
| margin,spacing | inteiro | R: 0–8192 |
| tiles | array | R: comprimento columns*rows |
| image | string | O no projeto; R no pacote; prefixo data:image/png,jpeg,webp,bmp ou gif com base64 (cada MIME separado, não lista literal) |
| profile,license | string | A: metadados usuais, não validados por validate |
| nativeAutotiles | objeto | O derivado: version:1, parentsReady:boolean, parents: mapa de IDs para arrays de IDs; não validado integralmente |

Tile: id inteiro igual ao índice, name string, tags array de strings, collision booleano, animation e autotile opcionais/null. Animation: frames array não vazio de índices válidos, frameMs inteiro 50–10000. Autotile: kind rm2003-d ou rm2003-water, anchor igual ao id. D exige área 3×4 disponível e dimensões pares; água exige chipset nativo e waterType correspondente à âncora, frameMs 50–10000. Não combinar animation e autotile ativos. Geometria mínima da imagem: 2*margin+columns*tileWidth+(columns-1)*spacing e análogo vertical. validate verifica prefixo, não decodificação; verifyTilesetImage decodifica e verifica dimensão mínima.

## Envelopes
Pacote: format rpg-map-maker-tileset, version 1, tileset objeto com imagem. Limite 40 MiB no arquivo individual de exportação/importação; tilesetPackage também limita comprimento da string de imagem a 40*1024*1024. Banco: format rpg-map-maker-tileset-bank, version 1, tilesets array 0–2000, IDs únicos, cada item válido como pacote. Arquivo de banco até 256 MiB no fluxo UI. Identidade compara id,source,columns,rows,tileWidth,tileHeight,margin,spacing; não é hash de pixels.

## Charset
| Campo | Tipo | Regra |
|---|---|---|
| id | string | R não vazia |
| name,source | string | R |
| profile | string | R: rm2003 |
| image | string | O no projeto/contexto; R banco; data:image/png;base64, seguido de caracteres base64 |
| characters | array | R: exatamente 8 |

Cada character: slot igual ao índice 0–7, name string, tags array de strings. Banco: format rpg-map-maker-charset-bank, version 1, charsets array 0–2000 na importação, IDs únicos. Importação de PNG exige 288×256; checkCharset sozinho não comprova dimensões nem decodificação. IDs gerados na importação usam rm2003- + primeiros 32 hex do SHA-256 do arquivo + '-' + modo de transparência; não recalcular IDs de bancos existentes.
