# storefront — orientações locais

Ler [AGENTS da raiz](../../AGENTS.md), [roteador](../../ia-context/CONTEXT_ROUTER.md), estado ativo e seção Next.js do [scaffold](../../ia-context/SCAFFOLD.md).

- Não impor camadas de backend ao frontend.
- src/app compõe rotas; src/features agrupa jornadas; src/components contém UI reutilizável.
- Não colocar segredos, acesso a banco ou cliente Kafka em código do navegador.
- Preço exibido e recomendação não autorizam compra; backend revalida.
- Tratar loading, erro, cold start, fallback e estados do pedido com acessibilidade.
- Estrutura não implementa Next.js. Não alegar servidor executável antes da configuração real.
