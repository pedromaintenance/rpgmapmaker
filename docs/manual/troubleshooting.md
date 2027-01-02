# Diagnóstico e recuperação
| Sintoma | Verificar | Ação segura |
|---|---|---|
| Projeto não restaurado | origem/perfil, salvamento anterior, confirmação | abrir backup; não limpar dados |
| Atlas sem imagem | imagem ausente, ID e geometria | carregar banco ou Religar original |
| Layout rejeitado | formato/version, IDs, RLE e dimensões | comparar catálogo e contratos |
| ID em conflito | origem e grade | preservar pacote anterior, não forçar ID |
| Charset ausente | banco, ID, slot, imagem | importar banco original |
| NPC parado | prévia, rota, colisão, limites | testar área livre |
| Terreno não adapta | raw, âncora, camada, perfil | corrigir referência |
| Colisão invisível | camadas ocultas | inspecionar overlay e metadados |
| Banco não salva | quota, bloqueio, modo privado | exportar recursos disponíveis, testar outro perfil |
| Arquivo grande | imagens base64 e limites | dividir acervo em pacotes sem mudar IDs |
## Escalonamento
Registre versão, origem, navegador, operação, mensagem exata, passos mínimos e resultado esperado. Reproduza com atlas demo ou recurso sintético antes de compartilhar. Remova imagens privadas e dados pessoais de anexos; mantenha cópia intacta localmente. Consulte [limitações](../LIMITACOES.md) e [validação](../VALIDACAO.md). Diagnósticos são orientações, não garantia de recuperação.
