# Fixtures D3.4
cases.json contém 24 casos sintéticos, sem assets proprietários. Cada caso possui schema, instance, expected.structural, expected.semantic e note. O catálogo fixture-atlas é metadado sem imagem; não certifica renderização. expected.semantic significa conformidade com invariantes de dados aplicáveis, não gameplay; casos estruturalmente inválidos são marcados false por convenção. Não importar o envelope cases.json como mapa: extraia instance e disponibilize o catálogo quando necessário.

## Resultado desta revisão
24/24 expectativas estruturais coincidiram com uma avaliação independente em JavaScript do subconjunto de palavras-chave usado nos schemas. Não é um motor certificado Draft 2020-12. Expectativas semânticas foram definidas por inspeção, não executadas contra o editor. Não foram testados roundtrip, limites máximos completos, imagens válidas ou navegador. Pendências passam à auditoria D6; não considerar certificação.

## Reproduzir com validador padrão
Na raiz do repositório, instalar jsonschema>=4.18 e executar python docs/fixtures/check_schemas.py. O script verifica meta-schemas e instâncias; não valida semântica. Script fornecido, ainda não executado nesta revisão.
