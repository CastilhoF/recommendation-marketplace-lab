# Roteador de contexto

Bootstrap: AGENTS.md, este roteador e .ia/current-task.md. Se existir tarefa ativa, verificar relação com a solicitação antes de editar. Usar rg para localizar arquivos e ampliar leitura por evidências.

| Tarefa | Ler |
| --- | --- |
| Scaffold e organização | [SCAFFOLD](SCAFFOLD.md), scripts/scaffolds/catalog.json e gerador afetado |
| Backend | Seção NestJS do SCAFFOLD, AGENTS da aplicação e [.agents/roles/backend](../.agents/roles/backend.md) |
| Frontend | Seção Next.js do SCAFFOLD, AGENTS do Storefront e [perfil](../.agents/roles/frontend.md) |
| IA e treinamento | AGENTS de Recommendation, [arquitetura](../docs/architecture.md) e [perfil](../.agents/roles/recommendation.md) |
| SAGA ou eventos | [SAGA](../docs/saga.md), [eventos](../docs/events.md), depois aplicação afetada |
| Entidades, cardinalidades ou persistência | [Modelo de domínio](../docs/domain-model.md), depois regras e aplicação afetada |
| Infraestrutura e setup | infra/README.md, scripts/README.md e arquivos executáveis envolvidos |
| Produto ou ampliação | [PRODUCT_CONTEXT](PRODUCT_CONTEXT.md), depois decisão relevante |
| Retomada | [AI_AGENT_OPERATIONS](AI_AGENT_OPERATIONS.md), estado e handoff do mesmo ID |
| Revisão | [Perfil de revisão](../.agents/roles/review.md), objetivo e diff atual |

Consultar templates só ao iniciar registros ou alterar scaffold. Não carregar .env, mapas pessoais, dumps ou logs como contexto padrão. Não presumir arquivos executáveis ainda não implementados.
