# Camadas e composição
O mapa possui de 1 a 12 camadas. A ordem de desenho segue o array, da primeira à última. + Camada cria no topo e seleciona; clique no nome ativa, duplo clique renomeia; ↑ move para cima na ordem de desenho (índice +1), ↓ para baixo; − remove com confirmação, exceto última camada. A caixa de visibilidade controla desenho, não colisão.
## Organização sugerida
| Camada | Conteúdo |
|---|---|
| Piso | Grama, terra, madeira |
| Arquitetura | Paredes e estruturas |
| Objetos | Mobília e decoração |
| Cobertura | Copas e telhados |
Nomes são convenções, não regras do motor. Eventos são independentes e desenhados depois das camadas no editor; cobertura não oculta NPC automaticamente.
## Colisão
Qualquer tile sólido em qualquer camada bloqueia o preview, mesmo oculto. Não marque piso como sólido para representar parede; use a camada de arquitetura. Alterar colisão do tile afeta todas as referências a ele no projeto. Não é configuração individual da célula.
## Exercício
Pinte piso em uma camada e objeto sólido em outra; alterne visibilidade e Colisão; observe que esconder o objeto não remove bloqueio. Use conta-gotas para recuperar camada visível superior. Exporte antes de remover camadas.
