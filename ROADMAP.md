# Roadmap

## v0.1 — Fundação
- [x] Editor manual em grid e camadas
- [x] Atlas múltiplos e importação de imagens local
- [x] Presets de recorte bruto de 16/32/48 px
- [x] Catálogo semântico, colisão e animação por quadros
- [x] Eventos declarativos
- [x] Exportação/importação RMM JSON v1 e armazenamento local

## v0.2 — Estúdio de tilesets
- [x] Visualização integral do atlas com seleção por retângulo e múltiplos tiles
- [x] Tags em lote, filtro e taxonomia livre (ex.: material:madeira, estilo:pixel)
- [ ] Taxonomia sugerida com vocabulário controlado
- [ ] Presets por família de tilesets: separar tiles simples e autotiles; validar com imagens autorizadas
- [x] Adaptador manual D para grupos 3×4 (composição de quadrantes, bordas e cantos)
- [ ] Classificação automática de blocos do chipset 2000/2003, água A/B e animações C; validar com atlas licenciado
- [x] Importação e exportação de catálogo sem imagens
- [x] Biblioteca persistente de atlas reutilizável entre projetos

## v0.2.1 — Fluxo externo
- [x] Remover gerador interno e interface de prompt
- [x] Exportação do catálogo completo e contrato de layout para ferramentas externas
- [x] Importação por arquivo ou texto de layout compacto, sem redefinir tilesets locais
- [x] Validação de referências, dimensões, eventos e linhas comprimidas
- [x] Exportação de layout independente das imagens e compatibilidade com JSON RMM v1

## v0.2.2 — Biblioteca local
- [x] Pacotes de tilesets completos com imagem, tags, animações e autotiles
- [x] Importação de vários pacotes; validação da imagem e metadados
- [x] Biblioteca IndexedDB independente do mapa, busca, carregamento e exportação
- [x] Proteção de ID/grade ao reutilizar pacotes
- [x] Resolver atlas ausentes de um layout diretamente a partir da biblioteca mediante confirmação

## v0.3.0 — Banco de Tilesets
- [x] Importação/exportação do banco em JSON completo
- [x] Persistência automática de importações e edições de metadados
- [x] Reutilização de imagem já catalogada e seleção direta do banco
- [x] Catálogo integral sem imagens para geração de mapas externa
- [x] Resolução de IDs do banco na importação de layouts
- [x] Solicitar armazenamento persistente ao navegador e manter backup exportável
- [ ] Navegação por coleções, tags hierárquicas e auditoria semântica
- [ ] Adaptador específico para blocos do chipset 2000/2003 e prévias de peças compostas

## v0.3 — Editor avançado
- [x] Carimbos/multi-tiles e seleção de atlas
- [ ] Seleção de regiões no mapa, mover/copiar/colar
- [ ] Pan, minimapa, zoom ancorado no cursor, redimensionamento sem perder conteúdo
- [ ] Regras de autotiling e conectividade por terrenos
- [ ] Bibliotecas de eventos e propriedades tipadas, preview de animações

## v0.4 — Interoperabilidade
- [ ] JSON Schema validável e CLI de validação
- [ ] Adaptadores de Tiled (JSON/TSX) e LDtk; investigar dados RPG Maker por versão
- [ ] Runtime de referência JS para jogos da Carcaça
- [ ] Exportação de mapas separados, manifesto de assets e referências relativas

## v0.5 — Validação e revisão de mapas externos
- [ ] Validação de conectividade, entradas/saídas, colisões, rotas e acessibilidade
- [ ] Relatórios de consistência de tags e estilos; não gerar nem alterar automaticamente o mapa
- [x] Contrato de entrada/saída para ferramentas externas sem exigir upload de imagens
- [ ] Ferramentas de revisão de mapas importados e correção manual

**Diretriz de produto:** a criação automática de mapas ocorre fora da ferramenta. O editor somente importa, interpreta, valida, permite edição manual e exporta.

## v0.3.1 — Autotiles nativos 2000/2003
- [x] Reconhecimento automático da grade 480×256 dos bancos existentes
- [x] Blocos D: 47 formas por vizinhança de oito células, relação de padrão-pai
- [x] Água A1/A2 e B: costa, interior, profundidade, animação em três fases
- [x] Bloco C: quatro quadros de animação vertical
- [x] Paleta de terrenos, opção fragmento bruto, referências JSON estáveis
- [x] Testes de 256 combinações de vizinhos e integração com banco/layout
- [ ] Refinar regras de profundidade e compatibilidade pixel a pixel com mapas de referência do editor original
- [ ] Autotiles próprios de XP, VX/Ace, MV/MZ e terrenos de atlas genéricos
- [ ] Composições de objetos e estruturas (casas, barcos, torres) com âncoras e presets

## v0.3.2 — Eventos móveis e ativações
- [x] Arraste de eventos com prévia, proteção contra destino ocupado e cancelamento
- [x] Edição de coordenadas, desfazer/refazer e preservação dos IDs e dados
- [x] Ativações independentes do tipo: botão ao lado, pisar e contato
- [x] JSON completo/compacto com compatibilidade retroativa e testes
- [ ] Runtime consumidor: interação, movimento, colisões, transferências e execução de eventos

## v0.3.3 — Duplicação de eventos
- [x] Seleção explícita de tile/evento; Enter ou duplo clique cria/edita
- [x] Copiar/colar com atalhos e botões; IDs independentes, dados preservados
- [x] Colagens repetidas na sessão, proteção contra substituição e histórico de edição

## v0.3.4 — Charsets e movimento de eventos
- [x] Importar folhas RM2000/2003 em lote, recorte por especificação e transparência configurável
- [x] Banco local persistente, backup JSON, nomes e tags por personagem
- [x] Gráficos de eventos, direção, repouso e animação
- [x] Movimento parado, aleatório e por rota; prévia não destrutiva, colisões e exportação declarativa
- [ ] Seletor de rotas visual no mapa, pausas e comandos de rota
- [ ] Profundidade dos personagens em relação às camadas de cobertura e outros formatos de spritesheets

## Ciclo documental — v0.3.4
- [x] Manual de operação, arquitetura, contrato JSON, protocolo IA e checklist de validação.
- [x] Índice central em [docs/README.md](docs/README.md).
- [ ] Retomar desenvolvimento funcional após revisão do usuário.

## Revisão documental 01 — acompanhamento
- [x] D1: inventário e rastreabilidade.
- [x] D2: arquitetura, algoritmos e ADRs retrospectivos.
- [x] D3: contratos formais (entregas registradas; auditoria pendente).
- [x] D4: manual e tutoriais (entregas registradas; reprodução pendente).
- [ ] D5: integração e IA.
- [ ] D6: portal e auditoria.
- [ ] Aprovação explícita do produtor. Revisão aberta; entregas não equivalem a aceite.


## Futuro — Banco privado de recursos (Google Apps)
**Status:** planejado, sem implementação; versão a definir após aprovação da revisão documental 01.

**Objetivo:** permitir que cada usuário salve, consulte e reutilize sua biblioteca privada de tilesets e charsets configurados, inclusive em outros dispositivos, sem publicar imagens no GitHub.

- [ ] Definir integração com Google Apps Script, autenticação Google e autorização por proprietário, verificadas no servidor.
- [ ] Avaliar Google Drive privado para imagens e Google Sheets para índice/metadados, ou alternativa adequada às quotas e ao volume.
- [ ] Salvar imagens e configurações completas: IDs estáveis, geometria, tags, colisões, autotiles, animações, slots e nomes de personagens.
- [ ] Consultar, pesquisar, filtrar, carregar, atualizar e excluir recursos do banco privado pelo editor.
- [ ] Resolver recursos ausentes de mapas por ID, consultando o banco privado autorizado quando necessário, mediante consentimento do usuário.
- [ ] Preservar IndexedDB, edição offline e importação/exportação JSON; definir sincronização explícita, cache local e tratamento de conflitos sem sobrescrita silenciosa.
- [ ] Avaliar autenticação do frontend estático, CORS, quotas, limites de transferência, integridade e recuperação de backups antes de escolher a arquitetura final.
- [ ] Garantir isolamento entre usuários, acesso mínimo, ausência de credenciais no código público e nenhuma publicação automática de assets privados.
- [ ] Testar acesso não autorizado, troca de conta, restauração em outro dispositivo, falhas de rede, conflitos de identidade e compatibilidade com mapas antigos.
- [ ] Atualizar ADRs de persistência, privacidade e distribuição e os contratos de interoperabilidade quando a arquitetura for aprovada.

**Critério de aceite futuro:** um usuário autorizado consegue recuperar seus tilesets e charsets configurados em outro dispositivo, mantendo IDs e metadados, sem expor a biblioteca a terceiros e sem perder a capacidade de trabalhar localmente.

Nenhum backend, planilha, pasta, credencial ou alteração funcional deve ser criado nesta fase documental. A proposta de Drive + Sheets é hipótese de arquitetura, não decisão definitiva.
