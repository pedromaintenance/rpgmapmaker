# Pipeline gráfico

draw(time) usa size para dimensões do Canvas, limpa e pinta fundo, percorre camadas visíveis em ordem e células row-major. paintTile resolve atlas, escolhe frame animado quando aplicável, usa composição de água ou D quando há vizinhança e raw não está ativo; caso contrário recorta tile físico. Imagem indisponível recebe preenchimento de diagnóstico. Interpolação de imagem desativada.

## Ordem de desenho
1. Fundo.
2. Camadas visíveis, de baixo para cima.
3. Overlay de colisão, se ativo (consulta inclusive camadas ocultas).
4. Grade, se ativa.
5. Eventos ordenados por y de posição visual, sprite ou marcador.
6. Seleção e feedback de edição.

Consequência: personagens são desenhados depois de todas as camadas, inclusive Cobertura. Oclusão por árvores e telhados não está implementada como ordenação de profundidade intercalada.

## NPC
eventPositions mantém âncoras intactas; atualiza ocupação sequencialmente; interpola passo por min(250,stepMs) milissegundos. paintEventSprite usa sequência 0,1,2,1 quando andando ou animateIdle; caso contrário frame configurado. Âncora inferior central; largura 24/16*size e altura 32/16*size. Timer de 110 ms não garante FPS fixo. Algoritmos de composição e movimento serão detalhados em D2.2.
