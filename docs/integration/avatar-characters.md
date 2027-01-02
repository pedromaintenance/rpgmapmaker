# Identidade e seleção de personagens — proposta
Preferência por usuário: {charsetId,slot,direction,frame}, vinculada à identidade autenticada no armazenamento do Avatar Upgrade, não no layout. Campos de animação e movimento do evento permanecem independentes. Validar charset autorizado e slot 0–7. Não armazenar email ou token no mapa.
## Resolução
1. Jogador: preferência própria válida; se ausente, solicitar escolha antes de entrar.
2. Casal: resolver outro membro a partir de vínculo autorizado no backend; se escolha válida disponível, substituir apenas gráfico do evento; se ausente ou indisponível, usar gráfico original. Não alterar âncora, ID, trigger ou movimento.
3. Jude: gráfico e movimento do evento configurado no mapa; não inferir identidade ou comportamento de uma folha.
4. Se recurso ausente, preservar preferência, oferecer nova escolha ou fallback explícito; nunca sobrescrever escolha remota por falha de rede.
## Offline e sincronização
Cache isolado por conta; sem cache autorizado, não mostrar dados do outro membro. Fallback original pode ser usado se autorizado. Atualização remota após autenticação; mudança de conta limpa estado visual anterior. Proposta de controle de concorrência por revisão de preferência, sem depender do relógio do cliente. Não pressupõe API existente.
## Privacidade
Somente membros autorizados consultam preferências do casal. Não expor emails, dados de saúde, medições ou imagens privadas em JSON público. Não copiar assets para repositório sem autorização.
