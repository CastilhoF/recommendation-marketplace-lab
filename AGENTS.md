# Orientações aos agentes

## Contexto e continuidade

Este é um projeto de estudos de Fernando Castilho na pós-graduação em Engenharia de IA Aplicada da UNIPDS. O aprendizado é parte da entrega: explicar motivos, conceitos aplicados e limitações.

Antes de editar:
1. Ler este arquivo, ia-context/CONTEXT_ROUTER.md e .ia/current-task.md. README.md é o índice humano; consultar instruções específicas do diretório afetado.
2. Consultar somente as rotas relevantes. Antes de alterar estrutura/código, ler a seção correspondente de ia-context/SCAFFOLD.md e o AGENTS.md da aplicação.
3. Conferir alterações existentes e preservar o trabalho do usuário.

Trabalhar em incrementos verificáveis. Uma tarefa pontual não autoriza implementar todas as fases. Registrar objetivo e aceite em .ia/current-task.md; seguir ia-context/AI_AGENT_OPERATIONS.md para checkpoints e handoff. Ao terminar, atualizar progresso e marcar ausência de tarefa ativa após cumprir o aceite. Diferenciar planejado, implementado e verificado. Não inventar comandos, integrações ou resultados de testes.

Documentação em português; identificadores técnicos e eventos em inglês consistente.

## Decisões estabelecidas

- Monorepo: apps/, packages/event-contracts/, docs/, infra/ e scripts/. Apps são versionados aqui, sem checkouts Git independentes.
- .ia/ contém estado operacional; ia-context/ contém regras duráveis e roteamento; .agents/ contém perfis de trabalho, sem execução automática.
- Microserviços seguem Clean Architecture por aplicação: domain, application, infrastructure, presentation e bootstrap. Módulos Nest são composição técnica em bootstrap; não usar src/modules como raiz de negócio.
- Next.js no frontend; NestJS em Commerce, Order, Inventory, Payment, Invoice e Notification.
- Commerce mantém usuários, catálogo e carrinho nas camadas da aplicação, sem src/modules como raiz arquitetural.
- Python em Recommendation e treinamento; framework e biblioteca neural ainda não escolhidos.
- PostgreSQL para dados de negócio, histórico, Outbox e deduplicação.
- Qdrant para embeddings e busca vetorial; Kafka para eventos.
- Docker Compose como alvo local inicial.
- Pagamento, documento e notificações demonstrativos.
- Catálogo único e uma moeda; sem expedição na primeira versão.
- Não adicionar bancos, Redis, LocalStack ou Kubernetes sem necessidade concreta.

Cada serviço é dono de seu banco e credenciais. Não acessar tabelas de outro serviço. Compartilhar contratos e utilitários, não regras de negócio ou entidades de persistência. Contratos devem atender TypeScript e Python. Adaptadores HTTP/Kafka não concentram regras do domínio.

Não substituir decisões por preferência da ferramenta. Registrar mudanças arquiteturais e seus motivos.

## Kafka e SAGA

- Checkout: commerce.checkout.events.v1; comportamento: commerce.behavior.events.v1.
- Um consumer group independente por serviço. Instâncias do mesmo serviço compartilham seu grupo.
- Chave de checkout: orderId, com particionamento estável por chave e processamento adequado por partição.
- Roteamento local por eventType. Evento conhecido irrelevante permite avançar offset. Evento inválido ou incompatível tem tratamento explícito.
- Eventos representam fatos; não introduzir um orquestrador central disfarçado.
- Seguir os contratos e estados em docs/events.md e docs/saga.md.
- OrderConfirmed é o pivot; Recommendation não bloqueia checkout.
- Após o pivot, recuperar tarefas posteriores sem cancelar automaticamente a compra.
- Compensação é operação auditável, não exclusão do histórico.
- Gravar mudança local e Outbox na mesma transação.
- Deduplicar por consumidor/eventId; efeito local, deduplicação e próxima Outbox são atômicos.
- Confirmar offsets após efeito durável, sem ultrapassar registros anteriores não resolvidos.
- Não prometer exactly-once entre Kafka, bancos e provedores externos.
- Cobrança/estorno têm idempotência e reconciliação de resultados desconhecidos.
- Persistir prazos e responsáveis por expiração e recuperação.
- Tratar estoque concorrente e pagamento aprovado após expiração de reserva.
- Retryable não significa loop infinito. Backoff para falhas transitórias; recuperação acompanhada para permanentes. DLQ não conclui SAGA.

## Recomendação

- Persistir histórico próprio antes de concluir seu processamento; Qdrant não substitui dataset.
- Compra confirmada vem do backend.
- Inserir evento ou vetor não treina a rede.
- Começar com baseline e experimento pequeno; evoluir para Two-Tower e Qdrant.
- Treinamento inicial manual em lote, independente da compra.
- Abandono depende de janela documentada e não significa rejeição automática.
- Controlar duplicidade, repetições e recência.
- Separar avaliação por tempo e ajustar transformações apenas no treino.
- Distinguir normalização de atributos e vetores. IDs não são grandezas.
- Versionar dados, transformações, modelo e índice; não misturar embeddings incompatíveis.
- Comparar Recall@K, NDCG@K, cobertura e latência com baseline.
- Dados sintéticos demonstram funcionamento, não qualidade real.
- Aplicar elegibilidade e fallback; checkout revalida preços e estoque.

## Implementação e entrega

- Manter setup reproduzível e idempotente; fixar versões quando escolhidas.
- Não inventar scripts ou comandos antes de implementá-los.
- Setup padrão não apaga volumes. Reset destrutivo é separado e explícito.
- Não publicar, fazer push, alterar permissões externas ou apagar dados sem autorização correspondente.
- Não expor segredos ou dados pessoais; usar .env.example sem credenciais reais quando necessário.
- Validar proporcionalmente: coerência e links na documentação; checks existentes e testes críticos no código.
- Priorizar transições, concorrência, duplicidade, compensação, timeout, recuperação e fallback.
- Informar alterações, razões, checks realizados e limitações. Não alegar verificações não executadas.
- Não inicializar Git, escolher licença, instalar dependências ou implementar serviços como efeito colateral de uma tarefa documental.
- Scaffold estrutural: python3 scripts/scaffold.py --all --check. Consultar ia-context/SCAFFOLD.md antes de alterar catálogo ou templates. Não criar/instalar skills por consequência de organizar perfis.
