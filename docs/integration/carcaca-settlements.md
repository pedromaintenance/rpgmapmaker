# Assentamentos e melhorias — proposta
Preservar infraestrutura econômica existente, mas apresentar melhorias compráveis e resultados observáveis. Ações autônomas de compra, venda, produção e alocação pertencem ao simulador; mapa não cria uma segunda economia.
## Projeção
Oficina, armazém, moradia, defesa e espaço ritual são tipos ilustrativos, não catálogo confirmado. Vínculo buildingId -> mapa/âncora. Estado de melhoria pode selecionar variante gráfica ou sobreposição autorizada; não alterar arquivo original. Mudança de colisão exige revalidar posições e saídas; se inválida, manter variante anterior e diagnosticar.
## Interface
Exibir estado, produção agregada, trabalhadores e melhorias disponíveis conforme dados reais do jogo. Compra usa handler autorizado, valida custo e estado, aplica uma vez. Sem exigir ordens individuais. Habitantes podem circular entre atividades; animação é representação, não prova de produção.
## Observabilidade
Proposta de métricas: população, ocupação, produção por período, estoque agregado, defesa, melhorias, eventos recentes. Não inventar valores quando dados ausentes. Mostrar distinção entre habitantes totais e visíveis. Histórico de decisões pode explicar mudanças sem expor controle granular obrigatório.
