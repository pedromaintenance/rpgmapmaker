# Eventos e ações Avatar Upgrade — proposta
Registro de ações sugerido, nomes abaixo não são APIs verificadas. Mapear para rotas reais somente após inspeção do código.
| Ação proposta | Destino | Efeito permitido |
|---|---|---|
| open_missions | Missões | Abrir interface |
| open_campaigns | Campanhas | Abrir interface |
| open_library | Estudos | Abrir interface se disponível |
| open_skills | Árvore de habilidades | Abrir interface |
| open_characteristics | Características | Abrir interface |
| open_planner | Planejamento | Abrir interface se disponível |
| open_avatar | Personalização | Abrir seleção |
| open_achievements | Conquistas | Abrir interface se disponível |
| exit_room | Menu anterior | Sair do mapa |
Exemplo data={"action":"open_missions"} com trigger action. Saída pode usar step em célula transitável. Ações desconhecidas não executam nada; oferecer menu convencional. Não inferir ação a partir de nome de evento. Interação com Casal pode abrir interface existente de interação somente se autorizada; não enviar mensagem, beijo ou desafio automaticamente.
## Estado
Abrir interface preserva sessão do mapa quando possível; voltar restaura posição válida. Recompensas e conclusão de missão seguem validações existentes do aplicativo. Nenhuma ação do mapa concede XP diretamente. Debounce por comando, impedir dupla abertura e transição concorrente. Acessibilidade: teclado, toque e menus alternativos; gamepad é opção futura, não requisito confirmado.
