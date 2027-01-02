# Conceitos fundamentais
Um tile é uma unidade gráfica; uma célula é uma posição do mapa. O atlas contém tiles em uma grade; tileset é o atlas com identidade e metadados. Charset contém sprites de personagens. Camadas empilham células; a ordem determina o desenho. Evento é uma entidade com coordenadas e configuração, independente das camadas. Colisão indica bloqueio, não aparência. Autotile adapta o desenho aos vizinhos; fragmento bruto preserva o recorte. Carimbo é uma seleção retangular de tiles.
## Coordenadas e escala
Origem (0,0) no canto superior esquerdo, X cresce à direita e Y para baixo. Em 8×6, a última célula é (7,5). Zoom de 32 px não altera o tile lógico de 16 px nem o JSON. Uma camada contém 48 posições nesse exemplo.
## Projeto e biblioteca
Projeto contém mapa, recursos e eventos; banco local guarda recursos reutilizáveis. Salvar local não equivale a exportar backup. Layout compacto depende de recursos identificados por ID. Não confundir nome de arquivo com identidade. Veja [contratos](../contracts/README.md).
