# Banco de Charsets
Abra Banco de Charsets no painel Eventos. Importe folhas autorizadas RM2000/2003 de 288×256 px; múltiplos arquivos podem ser selecionados. Cada folha possui oito slots, quatro colunas por duas linhas, cada slot 72×128, com 3 quadros de 24×32 em quatro direções.
| Linha no slot | Direção |
|---|---|
| 0 | Norte |
| 1 | Leste |
| 2 | Sul |
| 3 | Oeste |
Slots 0–3 na metade superior, 4–7 inferior. Interface mostra quadros 1–3; JSON usa 0–2. A imagem não precisa conter oito personagens diferentes.
## Transparência
Modo automático mantém alpha existente se houver pixel não opaco; caso contrário remove todas as ocorrências RGB da cor do primeiro pixel. Pode remover detalhes internos da mesma cor. Use preservar imagem se necessário. O ID deriva do hash dos bytes originais e modo de transparência; reimportar os mesmos bytes no mesmo modo reutiliza registro local.
## Catalogar e usar
Clique no personagem no banco para nomear e editar tags separadas por vírgulas. Busca considera nome da folha, personagens e tags. No evento, escolha Charset e Personagem / objeto, direção, quadro parado, Animar parado e tempo por quadro (50–2000 ms; padrão 150). Sem gráfico é válido. O sprite se ancora no centro inferior da célula e pode ocupar área visual maior sem ampliar colisão.
## Backup
Exporte banco JSON com imagens; restauração verifica dimensões e grava registros por ID, podendo substituir configurações existentes. Preserve backup anterior. Projeto completo exporta charsets usados, com imagens se habilitado; layout compacto mantém referências. Banco privado remoto somente roadmap.
