# JSON Schemas — D3.2

Draft 2020-12. Baseline v0.3.4 (index.html blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d). Perfil recomendado de autoria, não reprodução exata de todas as permissividades do parser. Seis envelopes e um arquivo compartilhado de definições.

- [common](common.schema.json)
- [project](project.schema.json)
- [layout](layout.schema.json)
- [tileset](tileset.schema.json)
- [tileset-bank](tileset-bank.schema.json)
- [charset-bank](charset-bank.schema.json)
- [context](context.schema.json)

## Uso offline
Instale jsonschema >=4.18 em ambiente Python. Execute na raiz do repositório:

```python
import json
from pathlib import Path
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

schemas = [json.loads(p.read_text(encoding="utf-8"))
           for p in Path("docs/schemas").glob("*.schema.json")]
registry = Registry().with_resources(
    (s["$id"], Resource.from_contents(s)) for s in schemas)
for s in schemas:
    Draft202012Validator.check_schema(s)
layout = next(s for s in schemas if s["$id"].endswith("/layout.schema.json"))
validator = Draft202012Validator(layout, registry=registry)
validator.validate(json.loads(Path("meu-mapa.json").read_text(encoding="utf-8")))
```

IDs URI identificam schemas; não pressupõem publicação no Pages. Registrar todos localmente evita resolução HTTP.

## Diferenças intencionais
IDs fornecidos devem ser strings não vazias, embora alguns parsers aceitem vazio ou substituam tipos inválidos. Imagens e metadados opcionais, quando presentes, devem ter tipos documentados; o parser tolera alguns valores falsy e metadados sem tipo. Null em animation/autotile é aceito; outros valores falsy não fazem parte do perfil. Prefixo MIME de atlas usa minúsculas (parser aceita variações de caixa). Campos extras são permitidos para compatibilidade, não constituem API garantida. O schema de contexto descreve saída, não entrada importável.

## Limites
Não verifica unicidade por ID, largura expandida RLE, comprimento dependente de dimensões, índices iguais à posição (exceto slots charset), referências, geometria, identidade, imagem decodificada, tamanho de arquivo, colisões ou gameplay. D3.3/D3.4 tratarão essas regras e testes. Não conectar estes schemas ao editor antes de aprovação.

Verificação realizada neste ciclo: leitura de volta dos sete JSONs e resolução estática de 22 referências. Meta-schema e validação de instâncias ainda pendentes; o exemplo Python acima é instrução, não resultado de teste.

[Fixtures e procedimento de verificação](../fixtures/README.md)
