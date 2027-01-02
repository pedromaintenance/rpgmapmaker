# Divergências, riscos e dívida técnica — revisão 01

Constatações estáticas da baseline v0.3.4. Não são correções implementadas nem bugs reproduzidos no navegador. Prioridades propostas: P1 integridade/interoperabilidade; P2 comportamento/qualidade; P3 evolução.

| ID | Prioridade | Constatação | Evidência e orientação atual |
|---|---|---|---|
| L01 | P1 | Projeto completo aceita IDs de evento duplicados | validate verifica tipo de id, não unicidade; normalizeLayout rejeita duplicatas. Exigir IDs únicos na autoria externa. |
| L02 | P1 | IDs de camada não garantidos no projeto completo | validate verifica nome, visible e cells; normalizeLayout controla IDs. Gerar IDs estáveis e únicos. |
| L03 | P1 | Charset referenciado pode faltar | validateEventVisual verifica formato de graphic.charset, não resolução. Conferir banco antes de exportar. |
| L04 | P1 | Eventos sobrepostos podem entrar por JSON | validate e normalizeLayout não rejeitam coordenadas repetidas; arraste/colagem protegem destino. Evitar sobreposição, pois seleção e ocupação podem ser ambíguas. |
| L05 | P2 | Payload data sem schema de gameplay | normalizeLayout usa data ou {}; validate não impõe contrato de ações. Definir contrato por jogo, não executar código. |
| L06 | P2 | Imagem incorporada não certificada por validate | regex de data URL não prova decodificação nem geometria. Testar importação visual. |
| L07 | P2 | Rota bloqueada não procura alternativa | advancePreview só avança índice após sucesso. Rotas fechadas devem ser construídas explicitamente. |
| L08 | P2 | Colisão em camada oculta | moveCandidate consulta todas as camadas. Visibilidade não é desativação de colisão. |
| L09 | P2 | Prévia depende da ordem de eventos | eventPositions atualiza ocupação sequencialmente e ordena desenho por y. Não prometer simultaneidade de movimento. |
| L10 | P2 | Persistência local não é backup remoto | três bases IndexedDB, projeto current; exportar bancos e projeto. |
| L11 | P3 | Runtime e triggers não executados | editor registra intenções; jogos implementam execução. |
| L12 | P3 | Compatibilidade gráfica não certificada | testes de coordenadas e composição não equivalem a comparação pixel a pixel com RM2003. |

## Tratamento
Não alterar código durante a revisão documental. D3 deve separar schema estrutural, validação semântica e recomendações mais restritivas. D6 deve verificar riscos com testes quando possível. Qualquer correção funcional será planejada após autorização. L01–L04 são riscos de integridade prioritários, não alegação de perda de dados já ocorrida.
