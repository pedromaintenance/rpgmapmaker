# Documentação RPG Map Maker — v0.3.4

Referência da versão funcional congelada. O editor é uma ferramenta de autoria, não uma engine de jogo.

- [Manual do usuário](USUARIO.md)
- [Contrato JSON e integração](INTEROPERABILIDADE.md)
- [Arquitetura e manutenção](ARQUITETURA.md)
- [Protocolo para IA](IA.md)
- [Checklist de validação](VALIDACAO.md)
- [Histórico e README](../README.md)
- [Roadmap](../ROADMAP.md)

Editor: https://pedromaintenance.github.io/rpgmapmaker/

A versão da aplicação (0.3.4) é independente da versão dos formatos JSON (1). Nenhuma mudança funcional faz parte deste ciclo.

## Revisão documental 01 (aberta)
- [Controle da revisão](REVISAO-01.md)
- [Inventário técnico](INVENTARIO.md)
- [Glossário](GLOSSARIO.md)
- [Rastreabilidade funcional](RASTREABILIDADE.md)
- [Limitações e riscos](LIMITACOES.md)

## Referência aprofundada D2.1
- [Arquitetura e ciclo de vida](architecture/overview.md)
- [Modelo de dados](architecture/data-model.md)
- [Estado do editor](architecture/editor-state.md)
- [Histórico](architecture/history.md)
- [Persistência](architecture/persistence.md)
- [Renderização](architecture/rendering.md)
- [Resolução de recursos](architecture/asset-resolution.md)

## Algoritmos — D2.2
- [autotile-rm2003.md](algorithms/autotile-rm2003.md)
- [water-composition.md](algorithms/water-composition.md)
- [editing.md](algorithms/editing.md)
- [npc-movement.md](algorithms/npc-movement.md)
- [charsets.md](algorithms/charsets.md)

## Decisões arquiteturais — D2.3
- [Índice de ADRs](adr/README.md)

## Contratos formais — D3.1
- [Dicionário de dados e formatos](contracts/README.md)

## D3.2 — JSON Schemas
[Especificações estruturais](schemas/README.md)

[Fixtures e procedimento de verificação](fixtures/README.md)

## Percurso de aprendizagem
[Comece aqui](getting-started/README.md) · [Interface](manual/interface.md) · [Ferramentas](manual/tools.md) · [Atalhos](manual/shortcuts.md)

## Recursos e terrenos
- [tilesets](manual/tilesets.md)
- [layers](manual/layers.md)
- [autotiles](manual/autotiles.md)
- [resource-workshop](manual/resource-workshop.md)

## Eventos e personagens
- [events](manual/events.md)
- [charsets](manual/charsets.md)
- [npc-movement](manual/npc-movement.md)
- [inhabited-workshop](manual/inhabited-workshop.md)

## Projetos guiados
- [Mapas de referência](examples/README.md)

## Preservação do acervo
- [local-storage](manual/local-storage.md)
- [import-export](manual/import-export.md)
- [library-management](manual/library-management.md)
- [backups](manual/backups.md)
- [troubleshooting](manual/troubleshooting.md)

## Integração com jogos
- [Contrato consumidor e critérios de conformidade](integration/README.md)
