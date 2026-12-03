# Contexto de produto

Objetivo: fixar os conceitos da pós-graduação construindo um marketplace com recomendação neural e compra distribuída. [README](../README.md) apresenta escopo e tecnologias; [arquitetura](../docs/architecture.md) registra limites.

Decisões: catálogo único, pagamento simulado, documento demonstrativo, SAGA coreografada sobre Kafka, PostgreSQL e Qdrant. O checkout tem prioridade de consistência e recomendação não bloqueia compra.

Todos os serviços backend seguem Clean Architecture por aplicação, sem um monólito de negócio abrangendo os serviços. Commerce mantém usuários, catálogo e carrinho no escopo já acordado, dentro das mesmas camadas e sem convenção src/modules/. Não dividir esses três em novos serviços por inferência.

Storefront usa organização própria de Next.js. Recommendation segue as mesmas fronteiras de dependência em Python, separando entrypoints de API, consumo e jobs.

Intenção histórica não autoriza feature nova. Frameworks, versões, autenticação e detalhes de persistência continuam pendentes até decisões explícitas de implementação.
