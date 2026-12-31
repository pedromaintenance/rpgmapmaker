# RPG Map Maker

Editor de mapas 2D por tiles, independente de engine. A primeira versão funciona em um único arquivo estático, sem dependências externas nem envio de imagens a servidores.

## Como testar
Abra `index.html` num navegador moderno ou publique a raiz do repositório no GitHub Pages. Use o atlas demonstrativo original ou importe arquivos seus. O editor não inclui assets de RPG Maker nem exige uma instalação dele.

## v0.2.0 — Estúdio de tilesets
- Visualização do atlas em sua disposição original, seleção retangular por arraste, carimbo com múltiplas peças e retângulo com repetição do padrão.
- Catálogo visual filtrável por nome, várias palavras ou tag, seleção múltipla e edição em lote de tags/colisão.
- Exportação de catálogo JSON sem imagens e importação sobre um atlas com grade idêntica; metadados podem ser reaproveitados entre mapas.
- Configuração de animações a partir de uma seleção de quadros.
- Autotile D de 3×4: selecione a âncora no canto superior esquerdo ou o bloco inteiro e ative **Autotile D**. A primeira linha contém a prévia, padrão-pai e cantos internos; as três seguintes formam a matriz de bordas. Ao pintar a âncora, os quadrantes são compostos em tempo real a partir dos vizinhos iguais na mesma camada. O atlas original agora inclui um exemplo de estrada (a partir do tile 16).
- Histórico de operações guarda referências às imagens sem serializá-las repetidamente.

### Interoperabilidade de autotiles
O formato continua RMM v1, com campo opcional `tiles[].autotile = {kind:"rm2003-d",anchor:16}`. A referência da célula continua a apontar para o tile-âncora. Para renderizar, calcule os oito vizinhos da mesma camada (mesmo atlas e ID). Para cada quadrante, selecione a posição correspondente da matriz 3×3 abaixo da primeira linha: segmento externo se o vizinho ortogonal falta, segmento central se existe. Se ambos os vizinhos ortogonais existem mas a diagonal não, use o quadrante respectivo do terceiro tile da primeira linha. Células sem vizinhos ortogonais usam a prévia da âncora. A implementação de referência está em `quarterSources` no editor. Não há alteração dos IDs antigos; leitores v1 sem suporte ao novo campo poderão exibir a prévia estática.

### Teste
Abra o atlas de demonstração, escolha a estrada de arenito com marcador verde, pinte uma forma em L ou retângulo; as bordas devem se ajustar. Selecione um retângulo de peças para testar carimbo, classifique a seleção em lote e exporte/importar o catálogo. Para executar testes lógicos: `node tests/core.test.cjs`.

## v0.1.0
- Mapas de 4–128 tiles por eixo; dimensões lógicas 16 px por padrão. Zoom independente da unidade lógica.
- Camadas ordenadas, visíveis/ocultas, adicionáveis e removíveis; terreno, objetos e cobertura por padrão.
- Pincel, borracha, preenchimento contíguo, retângulo, conta-gotas, desfazer/refazer.
- Vários atlas por projeto. Recorte em grade configurável (tile, margem e espaçamento); presets de 16/32/48 px para **recorte bruto** de imagens de RPG Maker ou outros editores. O adaptador configurável D foi adicionado na v0.2; outras famílias de autotile ainda são recortes brutos.
- Tags por tile, nome, colisão e animação por sequência de índices locais e duração.
- Eventos posicionados por célula, com tipo e dados JSON livres. A engine consumidora executa o comportamento.
- Geração local determinística (semente) por regras e tags, com modelos natural/interior/caverna. Não usa um modelo de linguagem. A opção de copiar instruções fornece o catálogo a uma IA externa para geração do JSON.
- Exportação/importação de projetos versionados. Imagens opcionais no JSON; sem imagens, religue os arquivos originais no editor.
- Salvar/restaurar um projeto localmente via IndexedDB.

## Contrato de interoperabilidade (RMM v1)
Coordenadas inteiras base zero. Células em ordem de linha (row-major), índice `y * width + x`. A ordem do array de camadas é de baixo para cima. Cada célula é `null` ou `{"set":"id-do-atlas","tile":0}`. Os índices dos atlas são locais, começando no zero.

Campos principais:
- `format`: literalmente `rpg-map-maker`; `version`: 1;
- `name`, `width`, `height`: identificação e dimensões em células;
- `tileWidth`, `tileHeight`: tamanho lógico de exibição em pixels (o recorte original pode ter outro tamanho);
- `tilesets`: atlas com `id`, `name`, `source`, `profile`, `tileWidth`, `tileHeight`, `margin`, `spacing`, `columns`, `rows`, `license`, `tiles` e opcionalmente `image` (data URL);
- `tiles`: metadados na ordem do atlas: `id`, `name`, `tags`, `collision`, `animation` (null ou `{frames:[0,1],frameMs:250}`);
- `layers`: `id`, `name`, `visible`, `cells`;
- `events`: `id`, `x`, `y`, `name`, `type`, `data`.

A engine deve resolver cada referência de tile pelo ID do atlas e calcular a origem do recorte como `margin + (tile % columns) * (tileWidth + spacing)` e `margin + floor(tile / columns) * (tileHeight + spacing)`. Colisão é propriedade do tile; a prévia considera todas as camadas. Animação usa os quadros do mesmo atlas. A visibilidade é um atributo de renderização. Eventos são dados declarativos, não código executável.

## Direitos de uso
Importe somente imagens que você possui ou pode utilizar sob licença. O editor não transfere imagens automaticamente, não concede licença sobre arquivos importados e desmarca a inclusão de imagens na exportação por padrão. O atlas de teste é criado proceduralmente pelo próprio editor. O usuário registra a origem/licença de cada atlas.

## Limitações atuais
A ferramenta não importa mapas nativos de RPG Maker, TMX/TSX ou LDtk, não resolve autotiling de água A/B, importação automática dos grupos nativos ou autotiles das versões posteriores, não executa eventos, nem tem interpretação de linguagem natural por LLM. O gerador reconhece palavras e tags e usa regras geométricas. O estado local depende da persistência do navegador; exporte JSON para backup. Perfis são presets de tamanho; o D é um adaptador manual, não uma importação integral de chipsets. A composição ainda não foi validada com um chipset 2003 de terceiros autorizado.

Veja [ROADMAP.md](ROADMAP.md).
