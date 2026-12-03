# notification — orientações locais

Ler [AGENTS da raiz](../../AGENTS.md), [roteador](../../ia-context/CONTEXT_ROUTER.md), estado ativo e seção NestJS do [scaffold](../../ia-context/SCAFFOLD.md).

- Clean Architecture por serviço: domain, application, infrastructure, presentation e bootstrap.
- Domínio e aplicação sem NestJS, ORM, Kafka ou HTTP.
- Portas pertencem à aplicação; adaptadores implementam; bootstrap compõe.
- Módulos Nest de composição ficam em bootstrap; não criar src/modules como raiz de negócio.
- Acesso exclusivo ao próprio banco; compartilhar somente contratos.
- Efeito local, deduplicação e Outbox atômicos quando aplicáveis.
- Validar transições, concorrência, duplicidade e compensação antes de declarar sucesso.
- Scaffold não implementa API ou consumidor. Criar componentes somente por necessidade do caso de uso.
