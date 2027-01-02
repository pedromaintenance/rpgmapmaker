# Conformidade do consumidor — casos propostos
Nenhum runtime foi implementado ou testado nesta etapa. Casos abaixo são critérios futuros; exemplos em ../examples usam atlas demo.
| Caso | Entrada | Resultado esperado |
|---|---|---|
| C01 | layout válido | grade e eventos normalizados |
| C02 | RLE excede largura | rejeição sem trocar mapa |
| C03 | atlas ausente | diagnóstico R03 |
| C04 | ID com grade incompatível | R04 |
| C05 | imagem indecodificável | R05 |
| C06 | eventos com ID repetido | R06 |
| C07 | spawn sólido | R07 |
| C08 | camada oculta sólida | bloqueio |
| C09 | raw em autotile | fragmento sem composição |
| C10 | charset slot 7, left, frame 2 | recorte x264 y224 |
| C11 | action em vizinho | uma chamada autorizada |
| C12 | step bloqueado | nenhuma chamada step |
| C13 | touch em destino sólido | chamada touch elegível |
| C14 | ação desconhecida | R08, sem execução |
| C15 | rota bloqueada | índice preservado |
| C16 | loop aberto | não teleporta |
| C17 | through fora do mapa | bloqueio |
| C18 | wander raio 2 | distância Manhattan <=2 |
| C19 | transição inválida | mapa anterior preservado |
| C20 | save de revisão incompatível | migração ou R09 |
| C21 | sessão movimenta NPC | âncora original intacta |
| C22 | recurso privado ausente | nenhuma consulta remota automática |
## Perfis
Estrutural: C01–07; navegação e visual: C08–10, C15–18; interação: C11–14; persistência: C19–22. Relatar capacidades não implementadas, não declarar conformidade total com testes parciais. Acrescentar comparação visual D/água, desempenho e segurança específicos do jogo. Executar exemplos e registrar versão, ambiente e resultados em D6 ou no ciclo funcional autorizado.
