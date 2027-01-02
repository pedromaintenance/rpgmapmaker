# Terrenos inteligentes e autotiles
## RPG Maker 2000/2003
Selecione perfil RM2003, recorte 16×16, margem e espaçamento zero. Uma grade 30×16 ativa configuração nativa (chipset convencional 480×256). Água A1/A2/B, terrenos D e animações C são reconhecidos. A detecção usa perfil e geometria; não garante que uma imagem arbitrária tenha conteúdo correto.
Abra Terrenos e escolha âncora. Pinte células adjacentes na mesma camada com fragmento bruto desativado. Bordas e cantos são compostos automaticamente; água distingue profundidades. No chipset nativo, fora do mapa é tratado como continuidade em situações previstas pelo algoritmo.
## Autotile D manual
Selecione bloco completo 3×4 de tiles com dimensões pares ou apenas seu canto superior esquerdo. Primeira linha: prévia, padrão-pai, cantos internos; três linhas seguintes: matriz de bordas 3×3. Clique Autotile D (3×4) e confirme. A âncora recebe configuração e perde animação anterior. Não use bloco arbitrário. Pinte um L, um quadrado e um anel para inspecionar cantos. Remover autotile altera metadados da âncora.
## Fragmento bruto
Pintar fragmento bruto (sem adaptar) usa recorte estático; não executa composição nem animação. Carimbos usam raw automaticamente. Use para detalhes fixos, não para desenhar terrenos adaptáveis.
## Animação
Selecione dois ou mais quadros e clique Animar seleção; âncora recebe sequência com 250 ms iniciais. Ajuste duração e índices nas propriedades, intervalo documentado 50–10000 ms. Autotile e animação comum não coexistem na mesma âncora. Água nativa tem composição animada própria; C usa quatro quadros de 180 ms. Não confundir com animação de NPC.
## Diagnóstico
Se bordas não adaptam: confira âncora, raw, camada, perfil e geometria. Se Terrenos vazio: confira metadados e filtros. Se água parece errada: confirme layout original do chipset. Consulte [algoritmo D](../algorithms/autotile-rm2003.md) e [água](../algorithms/water-composition.md). Exercícios ainda não testados no navegador.
