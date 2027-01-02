# Eventos e interações — v0.3.4
Selecione Evento na barra. Clique uma vez em célula para selecionar; Enter com canvas focado ou duplo clique abre o formulário. Célula vazia cria evento. Preencha nome, tipo, ativação, coordenadas e confirme. Tipos disponíveis: interação, NPC, teleporte, gatilho, tesouro, combate. São classificações declarativas, não scripts executados.
| Ativação | Quando o consumidor deve interpretar |
|---|---|
| action | Botão de interação em vizinho cardinal |
| step | Entrada efetiva na célula |
| touch | Tentativa de contato, inclusive passagem bloqueada |
O editor não executa essas ativações. Dados JSON livres são interpretados pelo jogo. Exemplo hipotético: {"action":"open_library"}; somente funciona se consumidor implementar essa ação. Não inserir credenciais ou código executável.
## Edição
Arraste evento para célula vazia; ou altere coordenadas no formulário. Ctrl+C copia evento selecionado; selecione vazio e Ctrl+V cola cópia independente com novo ID. Não substitui evento existente. Clipboard interno da sessão. Excluir evento no formulário; undo permite recuperar alterações recentes. Eventos importados podem apresentar sobreposições que a interface não permite criar. Confira coordenadas e IDs.
## Exercício
Crie balcão action, saída step e porta sólida touch. Copie balcão, mova cópia, altere nome e confira original. Exportar não implementa as ações. Exercício não executado nesta revisão.
