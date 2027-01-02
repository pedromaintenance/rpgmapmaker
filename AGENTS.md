# Instruções permanentes para desenvolvimento

## Produto
RPG Map Maker é um editor de autoria de mapas, não uma engine de gameplay nem um gerador interno. A geração por IA acontece externamente e entrega JSON. O produtor e alfa tester decide prioridades e aprova o encerramento de revisões.

## Estado atual
Revisão documental 01 aberta. Baseline funcional v0.3.4. Não alterar código funcional durante a revisão sem autorização. Consultar docs/REVISAO-01.md antes de trabalhar.

## Fontes de verdade
Código e testes descrevem comportamento implementado; documentação deve ser conferida contra ambos. ROADMAP descreve intenção futura, não capacidade disponível. Em divergência, registrar o problema, não inventar comportamento. Distinguir proposta, implementação, teste executado e aprovação.

## Regras
- Preservar IDs de atlas, charsets e eventos; não substituir referências por nomes.
- Preservar compatibilidade JSON v1; mudanças incompatíveis exigem migração e autorização.
- Não publicar assets privados ou proprietários.
- Não executar payload data como código.
- Separar estado de prévia, mapa estático e estado de gameplay.
- Não introduzir gerador interno.
- Em mudanças funcionais futuras, executar testes, revisar contratos e verificar publicação antes de alegar sucesso.
- Nunca declarar revisão encerrada sem aprovação explícita do produtor.

## Fluxo de trabalho
Ler README, ROADMAP, docs/README.md, docs/REVISAO-01.md e referências do domínio. Inspecionar fonte atual. Registrar alterações e limitações, versionar e fornecer links verificáveis. Não confundir commit com deploy nem teste lógico com teste visual.
