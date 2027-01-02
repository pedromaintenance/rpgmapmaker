# Checklist de validação

## Automatizado
Na raiz: node tests/core.test.cjs. Cobertura existente: flood, carimbos, layouts, bancos, identidade, metadados, autotiles, 256 vizinhanças, eventos, arraste, cópia, triggers, 96 recortes de charset, rotas, colisões e exportação. A execução desta suíte não foi repetida neste ciclo exclusivamente documental.

## Manual (marcar a cada release)
- [ ] Abrir versão publicada e conferir versão.
- [ ] Criar mapa, pintar, apagar, desfazer/refazer e salvar.
- [ ] Importar chipset 2003 autorizado, testar costa, água e terreno D.
- [ ] Exportar banco, restaurar em perfil separado, conferir IDs e tags.
- [ ] Importar folhas de charset em lote, conferir transparência e oito personagens por folha.
- [ ] Criar evento por Enter e duplo clique; mover, copiar e colar.
- [ ] Testar NPC fixo, aleatório, rota bloqueada, rota fechada e through.
- [ ] Encerrar prévia e conferir posições originais.
- [ ] Exportar projeto com imagens e layout compacto; reabrir ambos.
- [ ] Testar mapa legado sem graphic/movement/trigger.
- [ ] Verificar ausência de assets privados no repositório.

## Critério de aceite
Sem perda de dados, IDs preservados, erros compreensíveis, formatos v1 compatíveis e resultados manuais registrados. Testes de navegador e de integração com jogos são separados dos testes lógicos.
