# Contrato consumidor — proposta v0.1
## Fronteira
Editor produz definição imutável de mapa; consumidor mantém estado mutável separado. Não executar data como código. Formatos existentes permanecem v1; esta proposta não cria novo envelope obrigatório.
## Pipeline
1. Ler JSON com limites de tamanho e versão; rejeitar versão desconhecida.
2. Resolver recursos autorizados por ID estável, sem inventar índices. Projeto completo pode incorporar imagens; layout depende de catálogo/banco externo. Catálogo não é mapa.
3. Normalizar layout: expandir RLE por linha, validar width/height 4–128, camadas 1–12, referências e coordenadas base zero; ordem row-major y*width+x.
4. Validar grafo de referências, imagens decodificáveis, slots, IDs únicos e dimensões. Consumidor pode rejeitar entradas que editor aceita; documentar diagnóstico.
5. Preparar mapa candidato sem substituir mapa ativo; somente ativar após validação e resolução de spawn.
6. Instanciar estado de entidades e renderizador.
## Interfaces conceituais (não implementadas)
loadMap(input, assetResolver) -> definição ou diagnóstico; assetResolver.resolveTileset(id), resolveCharset(id) -> recurso ou ausência; enterMap(mapId, spawnId) -> estado; tick(dt), render(), interact(direction), saveState(). Podem ser síncronas ou assíncronas conforme engine.
## Resolução
ID de atlas, geometria e origem devem coincidir; igualdade não comprova pixels. Verificar imagem mínima e metadados. Charset RM2003 288×256, slots 0–7. Não consultar rede automaticamente nem expor assets privados. Resolver por manifesto autorizado do jogo; banco remoto futuro não é dependência. Recursos essenciais ausentes bloqueiam ativação; placeholders apenas em modo diagnóstico explícito.
## Diagnósticos propostos
R01 formato/versão; R02 dimensão/RLE; R03 referência ausente; R04 identidade incompatível; R05 imagem inválida; R06 ID duplicado; R07 spawn inválido; R08 ação não registrada; R09 estado incompatível. Informar caminho JSON, mapId e recurso, sem conteúdo privado.
