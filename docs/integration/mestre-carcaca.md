# Mestre da Carcaça — adaptador proposto D5.3
Especificação baseada nos requisitos anteriores do jogo e no contrato D5.1. Consulta ao README de MestreCarcaca retornou 404; código consumidor não inspecionado. Não representa integração implementada.
## Princípio
Assentamentos tomam decisões em segundo plano; jogador compra melhorias e observa resultados, sem microgerenciar grãos ou cada habitante. Map Maker é autoria espacial, não simulador econômico. Monstros Carcaça é referência de lore a consultar no ciclo funcional; não inventar espécies ou estatísticas a partir do mapa.
## Hierarquia
Região > assentamento > mapa exterior > edifício > interior. IDs estáveis externos, não nomes. Cripta e Grama Cortada são candidatos iniciais; mapas oficiais devem ser confirmados. Manifesto associa mapId, revisão, recursos, spawns e vínculos de domínio. Um assentamento pode ter vários mapas; mapa regional não precisa conter todos os habitantes.
## Responsabilidades
Editor: tiles, eventos, colisões, âncoras. Adaptador: renderização, navegação, projeção de habitantes, ações autorizadas. Simulador: habitantes, relações, produção, decisões, missões e combate. Persistência: estado do mundo e sincronização do jogo. Não modificar JSON de autoria para registrar progresso.
