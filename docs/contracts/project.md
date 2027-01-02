# Projeto completo e referências

Fonte: validate, fresh, exportData, prepareImport.

| Campo | Tipo | Regra |
|---|---|---|
| format | string | R: rpg-map-maker |
| version | inteiro | R: 1 |
| name | string | R; vazio aceito |
| width, height | inteiro | R: 4–128 cada |
| tileWidth, tileHeight | inteiro | R: 1–256 cada; padrão de criação 16 |
| tilesets | array | R: 1–100, IDs únicos |
| layers | array | R: 1–12 |
| events | array | R; sem limite explícito de quantidade |
| charsets | array | O; IDs únicos; imagem opcional |

## Camada
| Campo | Tipo | Regra |
|---|---|---|
| id | string | A: único, não exigido por validate |
| name | string | R; vazio aceito |
| visible | boolean | R |
| cells | array | R: exatamente width*height |

Cada célula é null ou referência {set,tile,raw?}. set resolve ID de atlas; tile inteiro 0 até tiles.length-1; raw booleano opcional, ausência equivale a falso na renderização. Índice y*width+x. raw não desativa colisão. Ordem de layers define desenho. ExportData(false) remove imagens; exportData(true) preserva imagens disponíveis, não garante que todas existam. Exportação normaliza trigger e inclui apenas charsets usados resolvidos.
