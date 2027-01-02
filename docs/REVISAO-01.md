# Revisão documental 01

**Estado: ABERTA — aprovação do produtor pendente.**
Baseline funcional: v0.3.4. Escopo documental; não adicionar funcionalidades.

| Etapa | Estado | Entregável |
|---|---|---|
| D1 | Entregas registradas; revisão aberta | Inventário, AGENTS, glossário, matriz de rastreabilidade |
| D2 | Entregas registradas; revisão aberta | Arquitetura, algoritmos, ADRs |
| D3 | Entregas registradas; revisão aberta | Schemas e dicionário de propriedades |
| D4 | Entregas registradas; revisão aberta | Manual, tutoriais e exemplos |
| D5 | Em andamento | Integração e protocolos IA |
| D6 | Pendente | Portal e auditoria final |

## Registro D1
Inspeção de index.html (blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d); inventário de 137 funções nomeadas e três bases IndexedDB. AGENTS.md registra diretrizes e separação de responsabilidades. Ainda faltam glossário, rastreabilidade funcional e confronto detalhado dos contratos com validadores. Nenhum teste funcional executado nesta etapa.

## Aceite
Cada etapa deve registrar evidências, lacunas e pendências. O término de D6 não encerra automaticamente a revisão. Somente aprovação explícita do produtor permite alterar o estado para concluída.

## Registro D1.2
Glossário, matriz de 24 capacidades e registro de 12 limitações adicionados. Confronto inicial de validate, normalizeLayout, validateEventVisual e movimento com contratos. Testes inspecionados, não executados. Auditoria de propriedades exaustiva fica em D3. Próximo passo D2.1: arquitetura e fluxo de dados. Nenhuma aprovação presumida.

## D2.1 — Arquitetura
Sete referências em docs/architecture produzidas a partir do blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Estado, histórico, persistência, renderização, modelo e resolução documentados. D2 permanece em andamento: algoritmos e ADRs pendentes. Sem testes executados ou mudanças funcionais.

## D2.2 — Algoritmos
Cinco referências em docs/algorithms: composição D, água, edição, NPCs e charsets. Fórmulas, exemplos e excertos do blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Sem execução de testes. D2.3 ADRs pendente; revisão aberta.

## D2.3 — Decisões arquiteturais
Dez ADRs retrospectivos e índice em docs/adr. Alternativas e justificativas reconstruídas são propostas editoriais, não atas históricas. D2 tem entregas registradas; aprovação pendente. Próximo: D3.1 inventário de propriedades e schemas estruturais. Nenhum teste funcional executado.

## D3.1 — Dicionário de dados
Sete documentos em docs/contracts, seis formatos, propriedades e diferenças de normalização. Fonte: blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Leitura estática, sem testes. Próximo D3.2: schemas. Revisão aberta.

## D3.2 — Schemas
Seis envelopes e definições compartilhadas em docs/schemas. Sete JSONs relidos e 22 referências resolvidas estaticamente. Perfil recomendado, não equivalência integral ao parser. Meta-schema e fixtures pendentes. Próximo D3.3. Revisão aberta.

## D3.3 — Validação semântica
20 invariantes, 25 diagnósticos documentais e protocolo gráfico/operacional. Leitura estática do blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d; sem execução de testes. Banco privado Google Apps somente roadmap. Próximo D3.4 fixtures e verificação dos schemas. Revisão aberta.

## D3.4 — Fixtures
24 casos sintéticos; 24/24 expectativas estruturais coincidiram com avaliador parcial independente JS. Script Python padrão fornecido, não executado; semântica, roundtrip e imagens pendentes D6. Entregas D3 registradas, sem certificação nem aprovação. Próximo D4.1 manual. Revisão aberta.

## D4.1 — Fundamentos e interface
Seis documentos em getting-started e manual, baseados no index.html blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Exercício ainda não executado no navegador; screenshots pendentes. Próximo D4.2. Revisão aberta.

## D4.2 — Recursos e terrenos
Quatro guias: tilesets, camadas, autotiles e oficina prática. Base index.html blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Exercícios e screenshots ainda pendentes de verificação no navegador. Próximo D4.3. Banco privado apenas roadmap. Revisão aberta.

## D4.3 — Eventos e NPCs
Quatro guias de eventos, charsets, movimento e oficina habitada. Base index.html blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Exercícios e screenshots pendentes de reprodução. Próximo D4.4. Banco privado somente roadmap. Revisão aberta.

## D4.4 — Projetos guiados
Quatro layouts demo e tutoriais, índice em docs/examples. Verificação estática RLE e BFS cardinal: [{"id":"communal-room","reachable":137,"events":3,"widths":true},{"id":"village","reachable":352,"events":3,"widths":true},{"id":"dungeon","reachable":204,"events":3,"widths":true},{"id":"coast","reachable":254,"events":2,"widths":true}]. Sem ocupação por eventos, sem teste no navegador. Próximo D4.5. Revisão aberta.

## D4.5 — Persistência e backups
Cinco guias de salvamento, formatos, bibliotecas, backup e diagnóstico. Fonte: index.html blob 03cdeabda77a0fcb267b2def92ff7faf46d8861d. Procedimentos propostos, restauração real e screenshots pendentes D6. D4 entregas registradas; não equivale a aceite. Próximo D5.1 runtime. Google Apps somente roadmap. Revisão aberta.

## D5.1 — Contrato consumidor
Seis documentos em docs/integration, incluindo 22 casos de aceite propostos. Contrato runtime v0.1 é proposta, formato editor v1 inalterado. Sem implementação ou testes runtime. Próximo D5.2 Avatar Upgrade. Revisão aberta.

## D5.2 — Avatar Upgrade
Quatro especificações e 18 casos de aceite propostos. Requisitos anteriores da Sala Comunal e D5.1; busca do repositório AvatarUpgrade sem resultados, código consumidor e mapa oficial não inspecionados. Nenhum jogo alterado, nenhum teste runtime. Próximo D5.3 Mestre da Carcaça. Revisão aberta.

## D5.3 — Mestre da Carcaça
Cinco especificações e 20 casos de aceite propostos. README consumidor retornou 404; código e mapas oficiais não inspecionados. Requisitos anteriores e D5.1 fundamentam proposta. Sem alteração funcional ou testes. Próximo D5.4 geração externa por IA. Revisão aberta.
