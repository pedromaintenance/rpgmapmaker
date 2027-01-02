# Salvamento e persistência local — v0.3.4
Salvar local grava o projeto atual com imagens disponíveis na IndexedDB, chave current. É um único ponto de recuperação, substituído a cada salvamento; não é histórico nem sincronização. Ao reabrir a página, aceite a restauração quando oferecida. Cancelar não apaga o registro. Antes de trocar de mapa, exporte JSON.
## Três acervos independentes
| Acervo | Conteúdo | Operação |
|---|---|---|
| Projeto | Mapa atual, atlas, eventos e charsets usados | Salvar local |
| Tilesets | Imagens e configurações reutilizáveis | Banco de Tilesets |
| Charsets | Folhas e nomes/tags dos slots | Banco de Charsets |
Salvar um mapa não equivale a copiar toda a biblioteca. As bases não compartilham uma transação. Histórico desfazer/refazer é da sessão.
## Riscos
Dados vinculados à origem web e perfil do navegador; outro computador, perfil ou domínio pode não enxergar o acervo. Limpeza de dados, quota e navegação privada podem causar perda. Proteger armazenamento solicita persistência ao navegador, não cria backup nem garante concessão. Falha de abertura na restauração pode ser silenciosa. Confirme a mensagem de salvamento e exporte arquivos externos.
Banco privado Google Apps é somente [roadmap](../../ROADMAP.md), não recurso disponível.
