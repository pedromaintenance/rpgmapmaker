# RPG Map Maker

**[Documentação consolidada v0.3.4](docs/README.md)** · [Manual](docs/USUARIO.md) · [Integração JSON](docs/INTEROPERABILIDADE.md) · [Editor online](https://pedromaintenance.github.io/rpgmapmaker/)

Editor de mapas 2D por tiles, independente de engine. A primeira versão funciona em um único arquivo estático, sem dependências externas nem envio de imagens a servidores.

## Como testar
Abra `index.html` num navegador moderno ou publique a raiz do repositório no GitHub Pages. Use o atlas demonstrativo original ou importe arquivos seus. O editor não inclui assets de RPG Maker nem exige uma instalação dele.

## v0.2.2 — Biblioteca local e pacotes de tilesets

O editor agora permite salvar, exportar e importar **tilesets completos configurados**, sem depender de um mapa.

- **Exportar tileset:** salva o atlas ativo como `nome.tileset.json`, incluindo a imagem original incorporada, o ID estável, as dimensões e o recorte, o perfil, a origem/licença, todos os nomes/tags, colisões, animações e autotiles.
- **Salvar na biblioteca:** guarda o atlas ativo no IndexedDB local, em uma base separada dos projetos. A biblioteca permanece disponível ao abrir outros mapas ou recarregar o navegador.
- **Importar tileset:** aceita um ou vários pacotes exportados pelo editor. São validados antes de serem guardados na biblioteca; arquivos inválidos são reportados individualmente.
- **Biblioteca local:** permite buscar por nome, tags, origem ou licença, carregar um tileset em qualquer mapa, exportá-lo novamente ou remover somente a cópia da biblioteca. Os arquivos já exportados e os mapas não são apagados.
- Carregar um pacote mantém o ID. Se o ID já estiver presente, a atualização de propriedades exige confirmação; se a origem ou a geometria da grade divergir, o editor rejeita a substituição para proteger referências existentes.
- O catálogo sem imagens continua separado, em **Gerenciar catálogo**. É útil para compartilhar metadados ou gerar mapas aqui sem transmitir imagens.

### Formato de pacote portátil

```json
{
  "format": "rpg-map-maker-tileset",
  "version": 1,
  "tileset": {
    "id": "ID original do atlas",
    "name": "Nome",
    "source": "arquivo.png",
    "profile": "generic",
    "tileWidth": 16,
    "tileHeight": 16,
    "margin": 0,
    "spacing": 0,
    "columns": 1,
    "rows": 1,
    "license": "Origem / licença",
    "image": "data:image/png;base64,...",
    "tiles": [{"id": 0, "name": "Tile 0", "tags": [], "collision": false, "animation": null}]
  }
}
```

O campo `image` deve conter a imagem real e válida; a expressão acima é apenas ilustrativa. Pacotes têm limite de 40 MB. Um arquivo de catálogo, sem a imagem, não é um pacote completo. Todo processamento ocorre localmente; a biblioteca não sincroniza entre dispositivos. Exporte os pacotes para manter cópias independentes e importe-os novamente em outro navegador quando necessário. Respeite as condições de licença, especialmente para distribuição.

## v0.2.1 — Fluxo externo de mapas

O RPG Map Maker é exclusivamente um editor de mapas e tilesets. Não possui gerador de mapas, modelos de linguagem, prompt ou geração procedural de cenários. A criação automática de layouts acontece fora do editor (por exemplo, em uma conversa com uma IA).

1. Importe e classifique os tilesets desejados.
2. Em **Mapas externos**, exporte o catálogo completo para geração externa. O arquivo `catalogo_mapa_contexto.json` contém IDs, tags, colisões, animações, autotiles, dimensões e instruções do formato, sem imagens.
3. Entregue o catálogo à ferramenta externa e produza um JSON de layout.
4. Use **Abrir JSON** ou **Colar JSON do mapa**. O editor valida o layout e utiliza os tilesets locais, preservando suas imagens e propriedades. A importação é desfazível.
5. Edite, revise e exporte o JSON completo ou apenas o layout.

### Layout externo compacto RMM v1

O layout utiliza `format: "rpg-map-maker-layout"` e `version: 1`. É independente dos arquivos gráficos, que precisam estar carregados no editor sob os mesmos IDs do catálogo. O arquivo completo `rpg-map-maker` v1 continua aceito.

Exemplo usando o atlas original:

```json
{
  "format": "rpg-map-maker-layout",
  "version": 1,
  "name": "Clareira",
  "width": 4,
  "height": 4,
  "tileWidth": 16,
  "tileHeight": 16,
  "legend": {
    "g": {"set": "demo", "tile": 0},
    "p": {"set": "demo", "tile": 16}
  },
  "layers": [
    {"name": "Terreno", "rows": ["g*4", "g p*2 g", "g p*2 g", "g*4"]},
    {"name": "Objetos", "rows": [".*4", ".*4", ".*4", ".*4"]}
  ],
  "events": []
}
```

- Cada linha deve expandir para exatamente `width` posições; forneça `height` linhas por camada.
- Tokens são separados por espaços; `.` representa uma célula vazia; `g*4` repete o token quatro vezes.
- A legenda informa referências exatas de atlas e tile. Alternativamente use `cells`, um array row-major de referências ou null, em vez de `rows`.
- `visible` é opcional (padrão true); IDs de camada e evento são opcionais (o editor cria se ausentes). Eventos usam coordenadas base zero.
- O layout não contém `tilesets` nem imagens. Se um ID não estiver carregado, importe o atlas correto antes de abrir o mapa. O editor não tenta inventar ou substituir tiles.
- O botão **Exportar apenas o mapa** gera o layout compacto, incluindo camadas e eventos. O botão **Exportar JSON** mantém o projeto completo com metadados dos tilesets.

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
A ferramenta não importa mapas nativos de RPG Maker, TMX/TSX ou LDtk, não resolve autotiling de água A/B, importação automática dos grupos nativos ou autotiles das versões posteriores, não executa eventos, nem realiza geração de mapas ou interpretação de linguagem natural por design. A geração é externa. O estado local depende da persistência do navegador; exporte JSON para backup. Perfis são presets de tamanho; o D é um adaptador manual, não uma importação integral de chipsets. A composição ainda não foi validada com um chipset 2003 de terceiros autorizado.

Veja [ROADMAP.md](ROADMAP.md).

## v0.3.0 — Banco de Tilesets

O banco é independente de mapas e fica em IndexedDB (mesma origem/perfil do navegador). Não há envio de atlas ao servidor. Importar imagem nova ou salvar propriedades/tags em lote, animação, autotile, metadados e religar imagem atualiza a entrada automaticamente. O seletor inclui entradas do banco ainda não carregadas. Reimportar uma imagem idêntica oferece reutilizar a configuração.
 
- **Banco de Tilesets → Importar JSON:** aceita pacotes individuais existentes e bancos completos. Antes de substituir IDs, valida estrutura, imagens e geometria; confirma atualizações. O banco é mesclado, não apaga entradas ausentes no arquivo.
- **Exportar banco completo:** JSON `rpg-map-maker-tileset-bank` v1, `tilesets` contém os objetos completos do formato de pacote individual, com imagem. Até 2000 entradas no banco; arquivo de até 256 MB, sujeito à cota do navegador. O limite de 100 tilesets por mapa permanece.
- **Exportar catálogo p/ ChatGPT:** todos os metadados do banco, IDs e contrato de layout, sem imagens.
- **Proteger armazenamento:** solicita persistência ao navegador quando suportado; a decisão é do navegador. Limpar dados do site ou trocar de perfil/dispositivo exige restaurar um backup.
- Importação de layout: resolve automaticamente os IDs referenciados no banco. Mapas completos sem imagens recuperam imagens de atlas com identidade/grade compatível. IDs ausentes ainda produzem erro nos layouts compactos.
- O projeto do mapa continua com seu salvamento local separado. Não há gerador interno.

Atlas fornecidos pelo usuário não são incluídos no repositório nem na publicação. A distribuição de bancos com imagens depende da licença dos ativos.

## v0.3.1 — Terrenos inteligentes (chipset RPG Maker 2000/2003)

A configuração automática é aplicada aos tilesets com perfil `rm2003`, grade exata 30×16 (16 px, sem margem ou espaçamento). Não é necessário reimportar os bancos antigos: ao carregar um atlas ou consultar o banco, os metadados inteligentes são derivados sem alterar os IDs originais. As configurações personalizadas de colisão, nomes, tags e animações existentes são preservadas; novas tags identificam as âncoras inteligentes. O JSON de banco exportado inclui a configuração calculada.

- Aba **Terrenos**: reúne os 12 terrenos D, costas A1/A2, água profunda B e as 3 animações C (mais autotiles configurados manualmente); peças vazias marcadas como "não pintar" não aparecem.
- Cada terreno D é composto por quatro quadrantes de 8×8, com 47 padrões possíveis derivados da presença dos oito vizinhos. Bordas externas e cantos côncavos são resolvidos ao desenhar. O padrão-pai é inferido por igualdade exata de pixels entre a amostra de fundo e as amostras de outros terrenos; o terreno-pai continua através de seus filhos.
- A água utiliza a arte de costa do bloco A quando toca terreno e os padrões de água do bloco B no interior. A1 e A2 permitem duas costas (a imagem define sua aparência), B representa água profunda, e as animações usam 0–1–2–1. A transição shallow/deep considera os vizinhos; as células fora do mapa continuam o terreno na borda do mapa. C possui quatro quadros verticais; cascatas conectam com água.
- Pincel, preenchimento, retângulo, borracha, desfazer e importação de layout utilizam a mesma regra de renderização; a célula guarda o ID da âncora, não uma variante fixa. A composição é por camada. Para escolher um fragmento fixo, use **Pintar fragmento bruto**; seleções retangulares de atlas/carimbos também preservam fragmentos brutos. A referência JSON pode conter `raw:true`, que desativa composição e animação. Layouts antigos que usavam um ID de âncora como fragmento agora são interpretados como terreno inteligente, a menos que tenham `raw:true`.
- IDs lógicos (índices físicos no nosso JSON, não IDs LCF): A1=0, A2=3, B=120, C=123–125; D=240,243,360,363,6,9,126,129,246,249,366,369. O catálogo exporta os metadados para a engine consumidora; a engine externa precisa implementar as mesmas regras.
- Compatibilidade específica do formato 2000/2003; atlas genéricos continuam com o adaptador D manual. Não há importador de mapas LCF, conversão automática de outros formatos, nem gerador de mapas interno.

Referências técnicas consultadas: [Makerpendium — AutoTile](https://www.makerpendium.de/wiki/AutoTile), [ChipSet](https://www.makerpendium.de/wiki/ChipSet), [EasyRPG Player](https://github.com/EasyRPG/Player/blob/master/src/tilemap_layer.cpp). Implementação independente por regra de quadrantes; nenhuma imagem do RTP foi adicionada ao repositório.

## v0.3.2 — Eventos móveis e formas de ativação

- Na ferramenta **Evento**, clique para criar/editar um evento ou arraste um marcador para outro tile. Soltar fora do mapa, sobre outro evento ou cancelar o gesto não altera o mapa. Desfazer/refazer preserva a identidade e os dados.
- Também é possível alterar X/Y pelo formulário do evento. O tipo (NPC, tesouro, teleporte etc.) é independente da ativação.
- O campo opcional `trigger` do evento passa a ser exportado em JSON completo e layout compacto. Arquivos anteriores sem esse campo continuam válidos e usam `action` por padrão.

| trigger | Marcador | Semântica para a engine consumidora |
| --- | --- | --- |
| `action` | A · dourado | Ativar com botão quando o jogador estiver num dos quatro tiles ortogonalmente adjacentes. |
| `step` | P · verde | Ativar ao entrar efetivamente no tile do evento (transição para ocupá-lo). |
| `touch` | T · azul | Ativar ao tentar entrar em contato com o tile, inclusive se bloqueado. |

As ativações são declarativas e não mudam a colisão dos tiles. A engine deve tratar o contato por tentativa nova de movimento, não por frame, e executar as ações em `data`. O editor não executa gameplay.

## v0.3.3 — Seleção e duplicação de eventos

- Na ferramenta **Evento**, um clique seleciona o tile (contorno branco). Enter ou duplo clique abre as propriedades do evento selecionado; em um tile vazio, abre a criação.
- Ctrl+C copia o evento selecionado; selecione um tile vazio e Ctrl+V cola. Os botões Copiar/Colar também permitem usar o recurso sem teclado.
- Cada cópia recebe um novo ID e novas coordenadas. Nome, tipo, ativação e dados são copiados integralmente, sem compartilhamento de objetos mutáveis. É possível colar várias vezes, inclusive após abrir outro mapa na mesma sessão.
- Colar em tile ocupado é bloqueado; cada colagem é uma operação no histórico de desfazer/refazer. O arraste continua funcionando. A área de transferência é interna à aba do editor, não altera o clipboard do sistema.

## v0.3.4 — Banco de charsets e eventos móveis

Na seção Eventos, abra **Banco de Charsets**, importe vários PNGs 288×256 ou um banco JSON. Cada folha RM2000/2003 tem 4×2 personagens, cada um com 3×4 quadros de 24×32. Linhas: norte, leste, sul, oeste. O índice do personagem é 0–7, em ordem de leitura. A transparência automática mantém alpha existente ou elimina a cor do primeiro pixel; selecione preservar imagem se necessário. Clique no personagem no banco para editar nome e tags. Exportação do banco inclui imagens; mantenha-o privado conforme a licença. Nenhum recurso proprietário acompanha o editor.

Em um evento, escolha charset, personagem, direção e quadro de repouso, animação parada e duração. Movimento: parado, aleatório (raio Manhattan) ou rota (N L S O). Intervalo em ms, repetição de rota e opção de atravessar colisões. **Prévia NPCs** simula o movimento sem alterar as coordenadas originais: entrar na edição ou clicar no mapa encerra a prévia. A prévia respeita limites, colisão dos tiles e ocupação de eventos (salvo atravessar). Rotas bloqueadas tentam novamente; não há busca de caminho. A simulação é apenas prévia, não a engine final.

JSON: os campos opcionais `graphic` (charset, slot, direction, frame, animateIdle, frameMs) e `movement` (type, stepMs, radius, route, loop, through) preservam aparência e movimento em exportação completa e layout compacto. O catálogo externo inclui metadados do banco (sem PNG). Exportação completa inclui metadados dos charsets usados e imagens somente se marcada a opção de incluir imagens; sem imagens, a resolução usa o ID do banco local. Eventos antigos sem esses campos continuam válidos. A engine de destino implementa movimento/ativação durante o jogo; os dados não são código executável.
