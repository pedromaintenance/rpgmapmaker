# Layout compacto

Fonte: normalizeLayout, layoutRef, compactLayout, resolveBankForMap.

| Campo | Tipo | Regra |
|---|---|---|
| format | string | R: rpg-map-maker-layout |
| version | inteiro | R: 1 |
| name | string | R: trim não vazio |
| width,height | inteiro | R: 4–128 |
| tileWidth,tileHeight | inteiro | O/N: null ou ausência herda contexto; resultado 1–256 |
| legend | objeto | O: chaves ASCII alfanuméricas, _ ou -, 1–32 caracteres; ponto reservado |
| layers | array | R: 1–12 |
| events | array | O/N: ausência vira [] |
| tilesets | qualquer | proibido, inclusive null |

Camada: name string não vazia após trim; id string não vazia ou gerado (inclusive tipo inválido é substituído); duplicata rejeitada; visible booleano opcional, padrão true. Exatamente uma representação: rows (height strings) ou cells (width*height referências/null). Cada token de rows é chave da legenda ou ponto, seguido opcionalmente de *N, N inteiro positivo sem zero inicial. Espaços em branco separam tokens. Cada linha expande exatamente width; repetição precisa ser inteiro seguro e não exceder espaço restante. Todas as referências da legenda são validadas, inclusive não utilizadas. Eventos normalizados conforme events.md. Campos extras de camada/evento são descartados na normalização; graphic e movement são clonados. Charsets vêm do contexto, não de um campo charsets do layout. Exportador usa t0,t1... por referência distinta (set,tile,raw), agrupa sequências contíguas por linha. Não exige que o JSON exportado seja byte a byte igual ao importado.
