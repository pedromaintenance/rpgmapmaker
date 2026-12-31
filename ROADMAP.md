# Roadmap

## v0.1 — Fundação
- [x] Editor manual em grid e camadas
- [x] Atlas múltiplos e importação de imagens local
- [x] Presets de recorte bruto de 16/32/48 px
- [x] Catálogo semântico, colisão e animação por quadros
- [x] Eventos declarativos
- [x] Gerador local por regras, tags e semente
- [x] Exportação/importação RMM JSON v1 e armazenamento local

## v0.2 — Estúdio de tilesets
- [x] Visualização integral do atlas com seleção por retângulo e múltiplos tiles
- [x] Tags em lote, filtro e taxonomia livre (ex.: material:madeira, estilo:pixel)
- [ ] Taxonomia sugerida com vocabulário controlado
- [ ] Presets por família de tilesets: separar tiles simples e autotiles; validar com imagens autorizadas
- [x] Adaptador manual D para grupos 3×4 (composição de quadrantes, bordas e cantos)
- [ ] Classificação automática de blocos do chipset 2000/2003, água A/B e animações C; validar com atlas licenciado
- [x] Importação e exportação de catálogo sem imagens
- [ ] Biblioteca persistente de atlas reutilizável entre projetos

## v0.3 — Editor avançado
- [x] Carimbos/multi-tiles e seleção de atlas
- [ ] Seleção de regiões no mapa, mover/copiar/colar
- [ ] Pan, minimapa, zoom ancorado no cursor, redimensionamento sem perder conteúdo
- [ ] Regras de autotiling e conectividade por terrenos
- [ ] Bibliotecas de eventos e propriedades tipadas, preview de animações

## v0.4 — Interoperabilidade
- [ ] JSON Schema validável e CLI de validação
- [ ] Adaptadores de Tiled (JSON/TSX) e LDtk; investigar dados RPG Maker por versão
- [ ] Runtime de referência JS para jogos da Carcaça
- [ ] Exportação de mapas separados, manifesto de assets e referências relativas

## v0.5 — Geração semântica
- [ ] Planejador estrutural independente de arte: terreno, cômodos, caminhos e pontos de interesse
- [ ] Mapeamento por tags e regras de adjacência; consistência de estilo
- [ ] Validação de conectividade, entradas/saídas, colisões, rotas e acessibilidade
- [ ] Contrato de entrada/saída para geração assistida por IA, sem exigir upload de assets
- [ ] Modo de revisão e edição local de mapas gerados
