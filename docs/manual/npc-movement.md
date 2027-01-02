# Movimento e prévia de NPCs
| Comportamento | Efeito |
|---|---|
| Parado | Mantém posição |
| Aleatório no entorno | Tenta passos cardinais dentro do raio Manhattan da âncora |
| Rota personalizada | Executa comandos em ordem |
Intervalo 150–10000 ms (padrão 600); raio 1–32 tiles (padrão 3). Rota aceita N L S O separados por espaços, vírgulas ou ponto e vírgula; até 128 comandos, ao menos um para rota. Repetir rota reinicia índice, não teleporta à origem. Ignorar colisões ignora tiles sólidos e outros eventos, não limites do mapa ou raio.
## Exemplo de patrulha
Em área livre, âncora (2,2), rota L L S O O N, repetição ligada. Posições: (3,2), (4,2), (4,3), (3,3), (2,3), (2,2). Intervalo 600 ms; duração nominal 3,6 s por volta sem bloqueios, sujeita ao agendamento da prévia. Uma rota L L repetida não volta ao início e pode parar no limite.
## Prévia
Clique Prévia NPCs para observar. Parar prévia restaura representação nas âncoras. Editar mapa encerra prévia. Exportação preserva coordenadas originais. Passo bloqueado em rota é tentado novamente; não há busca de caminho. Eventos são processados sequencialmente, logo ordem pode afetar encontros. Colisão considera camadas ocultas. Animação usa ciclo 0,1,2,1 enquanto caminha ou se Animar parado estiver ativo.
## Diagnóstico
NPC não anda: confira comportamento, prévia, rota, colisões, outros eventos e limites. Gráfico ausente: confira charset e imagem. Não confundir prévia com execução de missões, diálogos ou simulação persistente. Veja [algoritmo](../algorithms/npc-movement.md).
