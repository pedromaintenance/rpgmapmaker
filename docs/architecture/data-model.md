# Modelo de dados e invariantes

Fonte: validate, fresh, normalizeLayout, exportData. Contrato formal será aprofundado em D3.

```mermaid
erDiagram
 PROJECT ||--|{ LAYER : contains
 PROJECT ||--|{ TILESET : contains
 PROJECT ||--o{ EVENT : contains
 TILESET ||--|{ TILE : indexes
 LAYER ||--o{ CELL : contains
 CELL }o--o| TILE : references
 EVENT }o--o| CHARSET : graphic
 CHARSET ||--|{ CHARACTER : slots
```
Relações conceituais, não banco relacional. Células vazias são null; referência set/tile aponta para índice físico, raw opcional. Uma camada contém exatamente width*height posições. Ordem de camadas é ordem de desenho. Eventos têm coordenadas independentes das camadas.

## Invariantes garantidas por validate
Mapa 4–128 por eixo, tile lógico 1–256, 1–100 atlas, 1–12 camadas. Atlas com ID único, grade coerente e até 4096 tiles; tile.id coincide com índice; tags strings e collision booleano. Referências devem resolver para atlas e índice válido. Animação e autotile não coexistem. Eventos dentro do mapa, tipos de campos básicos e visual/movimento válidos. Charsets incorporados têm IDs únicos.

## Invariantes adicionais de autoria
IDs de eventos e camadas únicos e estáveis; não sobrepor eventos; garantir resolução de graphic.charset; manter caminhos acessíveis. Não são todas impostas pelo validador de projeto completo (ver LIMITACOES). Layout normaliza IDs ausentes e trigger legado; data ausente vira {}. Não confundir validação estrutural com jogabilidade.

## Coordenadas
Índice i=y*width+x; x=i%width; y=floor(i/width). Coordenadas de atlas independem do tamanho lógico do mapa. Zoom size é dimensão de exibição, não modifica tileWidth/Height. Sprite de charset tem 24×32 px nativos e âncora inferior central. Não usar nome de recurso como chave.
