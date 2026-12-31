# RPG Map Maker

Editor de mapas 2D por tiles, independente de engine. A primeira versão funciona em um único arquivo estático, sem dependências externas nem envio de imagens a servidores.

## Como testar
Abra `index.html` num navegador moderno ou publique a raiz do repositório no GitHub Pages. Use o atlas demonstrativo original ou importe arquivos seus. O editor não inclui assets de RPG Maker nem exige uma instalação dele.

## v0.1.0
- Mapas de 4–128 tiles por eixo; dimensões lógicas 16 px por padrão. Zoom independente da unidade lógica.
- Camadas ordenadas, visíveis/ocultas, adicionáveis e removíveis; terreno, objetos e cobertura por padrão.
- Pincel, borracha, preenchimento contíguo, retângulo, conta-gotas, desfazer/refazer.
- Vários atlas por projeto. Recorte em grade configurável (tile, margem e espaçamento); presets de 16/32/48 px para **recorte bruto** de imagens de RPG Maker ou outros editores. Não interpreta ainda autotiles/chipsets nativos.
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
A ferramenta não importa mapas nativos de RPG Maker, TMX/TSX ou LDtk, não resolve autotiling, não executa eventos, nem tem interpretação de linguagem natural por LLM. O gerador reconhece palavras e tags e usa regras geométricas. O estado local depende da persistência do navegador; exporte JSON para backup. Perfis são presets de tamanho, não decodificadores de formatos proprietários.

Veja [ROADMAP.md](ROADMAP.md).
