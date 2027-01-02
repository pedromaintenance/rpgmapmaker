# Avatar Upgrade — adaptador proposto D5.2
Status: especificação, não implementação. Base: requisitos previamente estabelecidos para Sala Comunal e contrato consumidor D5.1. A busca pelo repositório AvatarUpgrade não retornou resultados; não se afirma compatibilidade com código atual.
## Experiência
Sala Comunal é alternativa aos menus rápidos, não requisito para acessar missões. Ao entrar, carregar mapa oficial escolhido pelo produtor, resolver recursos, validar spawn e abrir seleção de personagem se primeira entrada sem preferência válida. Cancelar retorna ao menu sem alterar progresso. Não usar o mapa didático como substituto do mapa oficial.
## Personagens
Jogador usa sua escolha; evento Casal representa a escolha do outro membro autorizado, nunca a própria. Enquanto o outro não escolheu, usar gráfico configurado no evento Casal. Jude deve se movimentar conforme configuração de evento e charset autorizado. Identificar eventos por ID estável em manifesto externo; nomes servem para localizar inicialmente, não como chave permanente. Não publicar mapa familiar, imagens ou identificadores privados neste repositório.
## Responsabilidades
Editor: geometria, recursos, âncoras e movimento declarativo. Adaptador: resolver identidades e gráficos dinâmicos, entrada/saída, controles, câmera e handlers. Avatar Upgrade: autenticação, autorização, missões, campanhas, XP, características, habilidades e dados pessoais. Explorar não concede XP nem conclui missão por si só.
## Fluxo de implantação futuro
Inspecionar código real e mapa oficial; mapear IDs e ações existentes; criar adaptador; testar em ambiente separado; aprovar integração antes de publicar. Menus atuais permanecem disponíveis mesmo se mapa falhar.
