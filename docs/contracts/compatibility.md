# Matriz de diferenças e pendências

| Regra | Projeto | Layout |
|---|---|---|
| Nome vazio | aceito | rejeitado |
| Dimensão lógica ausente | rejeitada | herdada |
| ID de camada ausente | aceito | gerado |
| ID de evento ausente | rejeitado | gerado |
| ID duplicado camada/evento | não verificado | rejeitado |
| visible ausente | rejeitado | true |
| events ausente | rejeitado | [] |
| data null/ausente | aceito | {} |
| trigger ausente | aceito | action |
| graphic/movement null | aceito | aceito |
| charset inexistente | não verificado | não verificado |
| sobreposição de eventos | não verificada | não verificada |
| tilesets | obrigatório | proibido |

## Diretrizes para D3.2
Schemas devem indicar se descrevem entrada aceita ou saída canônica. Não transformar recomendações em alegações de comportamento atual. JSON Schema não resolve sozinho unicidade por propriedade, dimensões dependentes, expansão RLE, referências externas, geometria de atlas ou decodificação de imagem. D3.3 registrará essas verificações separadamente. D3.4 terá fixtures e resultados esperados. Não alterar validadores da aplicação nesta revisão.
