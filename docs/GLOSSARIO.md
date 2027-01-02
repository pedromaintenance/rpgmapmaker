# Glossário técnico — v0.3.4

Termos canônicos para documentação, IA e runtimes. A terminologia de gameplay não implica execução pelo editor.

| Termo | Definição |
|---|---|
| Projeto | Documento completo RMM v1, com mapa, metadados e recursos opcionais incorporados. |
| Layout | Documento compacto de autoria que referencia atlas existentes. |
| Mapa | Grade lógica retangular de células, camadas e eventos. |
| Célula | Posição x,y na grade, origem superior esquerda, base zero. |
| Tile | Unidade gráfica indexada em um atlas. |
| Tileset / atlas | Imagem e metadados de recorte e classificação dos tiles. |
| Chipset | Tileset no padrão RPG Maker 2000/2003; perfil nativo 480×256. |
| Charset | Folha de personagens RM2000/2003, 288×256, oito slots. |
| Slot | Índice 0–7 do personagem na folha. |
| Frame | Quadro 0–2 de uma direção do personagem; não confundir com tile. |
| Sprite | Representação gráfica desenhada de um personagem. |
| Camada | Array row-major de referências ou null, com visibilidade e ordem. |
| Referência | Par set/tile, com raw opcional. Não é imagem nem cópia de metadados. |
| Âncora de autotile | Índice físico que identifica uma família de terreno composto. |
| Âncora de evento | Coordenada inicial persistida do evento. |
| Quadrante | Fragmento de 8×8 usado na composição nativa de um tile de 16×16. |
| Vizinhança | Oito células adjacentes na mesma camada, usadas na composição. |
| Terreno-pai | Relação direcional de continuidade entre famílias de terreno. |
| Raw | Referência que desativa composição e animação de tile. |
| Carimbo | Seleção retangular de tiles aplicada como conjunto. |
| Colisão | Metadado booleano de tile consultado pela prévia de movimento. |
| Ocupação | Conjunto temporário de coordenadas de eventos na prévia. |
| Evento | Registro declarativo com posição, tipo, ativação, dados e visual/movimento opcionais. |
| Trigger | Intenção de ativação: action, step ou touch; execução cabe ao jogo. |
| Payload | Campo data do evento; dados declarativos, nunca código a executar. |
| NPC | Personagem não controlado pelo jogador, representável por evento. |
| Prévia | Simulação temporária de movimento, sem gravar posições no mapa. |
| Runtime | Consumidor do mapa que implementa gameplay e estado de sessão. |
| Wander | Movimento aleatório limitado pela distância Manhattan da âncora. |
| Route | Sequência de direções; avanço de índice apenas após passo válido. |
| Through | Ignora colisão e ocupação na prévia, mas não limites do mapa nem raio wander. |
| Banco | Coleção persistente de recursos reutilizáveis, independente do projeto. |
| Catálogo/contexto | Metadados sem imagens para geração externa; contexto contém atlas do projeto e charsets disponíveis. |
| ID estável | Identificador que deve sobreviver a renomeações e exportações. |
| RLE | Compressão de linhas por token*N; ponto representa vazio. |
| Row-major | Índice linear y*width+x. |
| Round-trip | Exportar e importar preservando os dados relevantes. |
| Fixture | Entrada reproduzível usada em teste. |
| Baseline | Versão funcional de referência, atualmente 0.3.4. |
| ADR | Registro de decisão arquitetural, com evidência e alternativas. |

## Convenções
Usar tile para recurso gráfico e célula para posição. Distinguir âncora de evento e de autotile. Não chamar prévia de runtime. Versão da aplicação e versão de formato são independentes. IDs não são nomes de exibição.
