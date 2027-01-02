# Manual do usuário

## Primeiro mapa
1. Abra o editor no navegador. Crie um mapa de 4 a 128 células por eixo.
2. Importe um atlas autorizado. Para chipset RM2000/2003 use o perfil correspondente (480×256, tiles de 16×16).
3. Organize camadas de baixo para cima: terreno, objetos, cobertura. Até 12 camadas.
4. Selecione o tile e pinte. Use borracha, preenchimento, retângulo ou conta-gotas conforme necessário. Arraste no atlas para selecionar um carimbo retangular.
5. Revise colisões e eventos. Salve localmente e exporte JSON completo com imagens para backup.

## Banco de Tilesets
O banco é independente do mapa. Classifique peças com nomes, tags e colisão; edições de metadados são persistidas. Use tags consistentes, por exemplo material:madeira, ambiente:interior, objeto:porta (convenção sugerida, não obrigatória). Exporte o banco completo para reutilizar em outro navegador. O catálogo sem imagens serve para IA, não para restaurar os gráficos.

## Terrenos inteligentes
A aba Terrenos reúne âncoras de água, costas, terrenos D e animações C do chipset 2003. Pinte a âncora, não cada borda. A composição depende dos vizinhos na mesma camada. Para peças decorativas fixas, use Pintar fragmento bruto. Carimbos retangulares preservam fragmentos brutos. Colisão é propriedade do tile, não da imagem.

## Eventos
Na ferramenta Evento, clique uma vez para selecionar. Enter ou duplo clique cria/edita. Arraste para mover. Ctrl+C e Ctrl+V duplicam para um tile vazio; o novo evento recebe ID independente. Os atalhos não substituem a edição normal de texto. Desfazer/refazer recupera alterações.
Ativação: action (botão ao lado), step (entrar), touch (tentar contato). Tipo e dados JSON descrevem o que a engine fará; não são executados pelo editor.

## Personagens
Abra Banco de Charsets na seção Eventos. Importe PNGs 288×256 em lote; cada folha tem oito personagens. A transparência automática preserva alpha existente ou remove a cor do primeiro pixel; use a opção de preservar se o resultado for inadequado. Nomeie e classifique cada personagem. Exporte o banco.
Edite um evento, selecione folha, personagem, direção e quadro de repouso. Configure animação parada e movimento: fixo, aleatório ou rota. O raio aleatório usa distância Manhattan. Rotas repetidas não retornam automaticamente ao ponto inicial: desenhe uma rota fechada se desejar patrulha cíclica. Prévia NPCs simula sem gravar novas posições. Se o NPC parar, verifique colisão, limites, ocupação e rota.

## Backup e transferência
Salvamento local do projeto é explícito e guarda o projeto corrente. Bancos ficam em IndexedDB no perfil e origem do navegador; não são sincronizados. Exporte três arquivos: mapa completo com imagens, banco de tilesets e banco de charsets. Em outro dispositivo importe os bancos antes do layout compacto. Não limpe dados do site sem backup. Não distribua imagens sem licença.

## Problemas comuns
- Mapa sem gráficos: confira IDs e importe os bancos originais.
- Bordas inesperadas: confira perfil, camada e opção de fragmento bruto.
- NPC imóvel: confira movimento, intervalo e obstáculos.
- Versão antiga: recarregue o editor e confira a versão exibida.
- Falha de armazenamento: exporte imediatamente e verifique a cota do navegador.

## Percurso de aprendizagem
[Comece aqui](getting-started/README.md) · [Interface](manual/interface.md) · [Ferramentas](manual/tools.md) · [Atalhos](manual/shortcuts.md)
