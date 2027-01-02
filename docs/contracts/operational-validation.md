# Auditoria gráfica e operacional
Protocolo proposto, não implementado. A validação estrutural/semântica precede esta etapa.
## Renderização
Resolver cada atlas e charset utilizado; decodificar imagens; conferir dimensões mínimas do atlas: 2*margin+columns*tileWidth+(columns-1)*spacing e equivalente vertical. Charset RM2003: 288×256. Distinguir imagem ausente de inválida. Conferir raw, animação, cobertura e composição; não afirmar equivalência pixel a pixel sem referência licenciada.
## Navegabilidade
Construir grafo de células com arestas cardinais. Para o perfil de colisão do preview, uma célula é sólida se qualquer camada tem tile collision=true, inclusive camada oculta. Ocupação dinâmica deve ser avaliada separadamente. BFS a partir de spawn declarado pelo consumidor, sem assumir que o primeiro evento é spawn. O(N) tempo e memória para N=width*height. Para action, testar vizinhos cardinais acessíveis; para step, testar a própria célula; para touch, testar possibilidade de tentativa de contato. Regras de portas, teleporte, passagem e objetivos são do consumidor.
Exemplo 4×4: spawn (0,0), parede sólida em x=1 em todas as linhas, objetivo step (3,3). Apenas quatro células alcançáveis; objetivo inacessível no perfil estático. Uma porta que muda colisão pode alterar conclusão.
## Rotas
Simular cada comando a partir da âncora, conferir limites e colisão; não tratar loop como retorno automático. Para wander, verificar raio Manhattan e região alcançável. through ignora colisão/ocupação, não limites ou raio. Não certificar comportamento dinâmico apenas com grafo estático.
## Relatório
Separar rejeições estruturais, referências não resolvidas, avisos gráficos e hipóteses operacionais. Registrar perfil de regras, versão, recursos utilizados e coordenadas. Nenhuma correção automática. D3.4 produzirá fixtures; D5 especificará runtime por jogo.
