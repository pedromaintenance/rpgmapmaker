# Backup e recuperação
## Rotina recomendada (manual)
Após sessão relevante, exporte projeto completo com imagens, banco completo de tilesets e banco JSON de charsets. Guarde também imagens originais autorizadas e layouts compactos úteis. Use pasta datada AAAA-MM-DD e mantenha pelo menos duas gerações em locais independentes sob seu controle. Não sobrescreva a única cópia.
## Migração para outro computador
1. Preserve acervo de origem; não limpe navegador.
2. Abra editor em perfil de teste no destino.
3. Importe banco de tilesets e banco de charsets.
4. Abra projeto completo; confira dimensões, camadas, imagens, eventos, slots, tags e colisões.
5. Importe um layout compacto conhecido e confira resolução dos IDs.
6. Teste prévia NPC e exporte novamente; compare conteúdo semântico.
7. Só considere migração aceita depois da inspeção visual e da conferência dos recursos.
## Manifesto manual sugerido
Data, versão do editor, nomes dos três arquivos, tamanho, quantidade de recursos, responsável, resultado de restauração. Hash SHA-256 opcional calculado fora do editor; não é funcionalidade atual.
## Recuperação parcial
Layout sozinho não contém imagens. Recupere bancos ou originais; sem eles, aparência pode não ser recuperável. Se um pacote conflitar, preserve ambas as cópias e investigue identidade. Não apague IndexedDB como primeira tentativa. Não há backup remoto automático. Procedimento ainda não ensaiado nesta revisão.
