# Renderização e navegação — proposta
## Coordenadas
Tile lógico (x,y), origem superior esquerda; índice y*width+x. Pixel lógico x*tileWidth,y*tileHeight; escala e câmera são apresentação, nunca alteram colisão. Sprite ancorado no centro inferior da célula, quadro 24×32 RM2003. Ver algoritmos de charsets.
## Camadas
Renderizar camadas visíveis na ordem declarada, depois personagens ordenados por y visual para paridade com editor v0.3.4. Cobertura sobre personagens é extensão futura, não inferir por nome de camada. raw=true desativa composição e animação do tile. Para paridade visual implementar [D](../algorithms/autotile-rm2003.md) e [água](../algorithms/water-composition.md), inclusive vizinhança, parentes e fases; fallback estático deve ser declarado como compatibilidade parcial.
## Colisão
Célula sólida se qualquer camada (mesmo oculta) possui tile com collision=true. Limites sempre bloqueiam. Ocupação dinâmica separada; jogador e entidades têm posição lógica inteira, interpolação somente visual. Não inferir colisão pelo tamanho do sprite. through ignora tiles/ocupação, não limites; wander mantém raio Manhattan.
## Navegação
Movimento cardinal como perfil de referência. Verificar destino antes de confirmar passo; step somente após entrada. BFS estática serve para diagnóstico de acessibilidade, não pathfinding obrigatório. Spawn não faz parte do layout v1: consumidor deve fornecer âncora externa válida e transitável, não escolher silenciosamente (0,0). Se ocupado, aplicar política explícita de falha ou busca determinística documentada.
