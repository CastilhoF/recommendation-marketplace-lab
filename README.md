# Recommendation Marketplace Lab

Projeto de estudos de Fernando Castilho na pós-graduação em Engenharia de IA Aplicada da UNIPDS. Um marketplace educacional para praticar redes neurais, busca vetorial e transações distribuídas com SAGA coreografada.

## Estado atual

Documentação, contexto de IA e scaffolds estruturais disponíveis, com gerador local em Python. Nenhuma aplicação funcional, rede neural, infraestrutura executável ou script de setup do ambiente foi implementado. A arquitetura abaixo é o alvo do projeto.

## Objetivos

- Entender preparação de dados, normalização, embeddings, treinamento, inferência e avaliação.
- Comparar recomendações neurais com um baseline.
- Implementar eventos, Outbox, idempotência, compensações e recuperação.
- Manter decisões e contexto para continuidade entre sessões e ferramentas de IA.

## Stack planejada

| Componente | Tecnologia | Responsabilidade |
| --- | --- | --- |
| Storefront | Next.js / TypeScript | Catálogo, autenticação, carrinho e estado da compra |
| Commerce | NestJS / TypeScript | Usuários, catálogo e carrinho nas camadas da aplicação |
| Order | NestJS / TypeScript | Pedido, fotografia dos valores e confirmação |
| Inventory | NestJS / TypeScript | Reserva, baixa e compensação de estoque |
| Payment | NestJS / TypeScript | Pagamento simulado, reconciliação e estorno |
| Invoice | NestJS / TypeScript | Documento demonstrativo de compra |
| Notification | NestJS / TypeScript | Notificações simuladas |
| Recommendation | Python | Histórico, preparação, treinamento e API de inferência |
| PostgreSQL | Banco relacional | Dados de negócio, histórico, Outbox e deduplicação |
| Qdrant | Banco vetorial | Embeddings e recuperação por similaridade |
| Kafka | Mensageria | Eventos de checkout e comportamento |
| Docker Compose | Ambiente local | Dependências reproduzíveis |

Framework Python, biblioteca neural, versões e gerenciadores de pacotes ainda serão definidos. Não adicionar Redis, MongoDB, LocalStack ou Kubernetes na etapa inicial.

## Escopo inicial

Catálogo único, uma moeda, dados fictícios e pagamento simulado. Vendedores independentes, split, comissões, expedição e emissão fiscal real ficam fora da primeira versão.

Visitantes recebem o catálogo geral; usuários com histórico recebem recomendações. Usuários novos, poucos candidatos e falhas de recomendação acionam fallback. O backend revalida preços e estoque no checkout.

## Estrutura

```text
apps/
  storefront/
  commerce/
  order/
  inventory/
  payment/
  invoice/
  notification/
  recommendation/
packages/
  event-contracts/
docs/
infra/
scripts/
.ia/
.agents/
ia-context/
AGENTS.md
README.md
```

As aplicações têm scaffolds estruturais, README e AGENTS locais, sem código de produto ou dependências. Backend segue Clean Architecture por serviço; Storefront tem organização própria de Next.js. Contratos compartilhados devem atender TypeScript e Python.

## Contexto de IA e scaffolds

.ia/ mantém tarefa ativa e handoff; ia-context/ roteia contexto permanente; .agents/ organiza perfis de backend, frontend, IA e revisão. Esse conteúdo não instala ferramentas nem dispara agentes.

A estrutura versiona apps/ neste monorepo. O padrão de contexto foi adaptado do Hub Fight, mas seus checkouts independentes, integrações e regras pessoais não foram copiados.

Ver [scaffold](ia-context/SCAFFOLD.md), [roteador](ia-context/CONTEXT_ROUTER.md) e [operação dos agentes](ia-context/AI_AGENT_OPERATIONS.md).

## Dados e eventos

Uma instância PostgreSQL local poderá hospedar bancos e credenciais separados por serviço. Nenhum serviço acessa tabelas de outro. Recommendation mantém seu próprio histórico de treinamento.

Qdrant guarda embeddings; inserir vetores não treina uma rede automaticamente. Modelos e transformações ficam inicialmente em volume persistente, identificados por versão.

O tópico `commerce.checkout.events.v1` é compartilhado pela SAGA. Cada serviço tem seu próprio consumer group e filtra localmente por `eventType`. A chave Kafka é `orderId`. Comportamento usa `commerce.behavior.events.v1`.

## SAGA

Fluxo de sucesso planejado:

`OrderCreated → InventoryReserved → PaymentCaptured → InventoryCommitted → OrderConfirmed`

`OrderConfirmed` é o pivot de negócio. Antes dele, operações podem ser compensadas. Depois dele, Invoice e Notification devem concluir com recuperação idempotente. Recommendation observa a compra sem bloquear sua conclusão.

Essa classificação pertence às transações e vale também para coreografia. Não haverá um orquestrador central.

## Roteiro

1. Estados, contratos, falhas e compensações.
2. Ambiente local e primeiro produtor/consumidor.
3. Experimento pequeno de IA com baseline e rede neural.
4. Commerce e frontend até criar pedido pendente.
5. Order e Inventory com Outbox e deduplicação.
6. Caminho de sucesso com Payment simulado.
7. Compensações, reconciliação, timeouts e recuperação.
8. Invoice e Notification.
9. Histórico de comportamento e compras.
10. Two-Tower, Qdrant e recomendações integradas.
11. Avaliação e demonstração pública.

Primeiro marco integrado: uma compra concluída aparece no histórico de Recommendation, sem efeitos duplicados após reentrega.

## Documentação

- [Classes e relacionamentos do marketplace](docs/domain-model.md)
- [Arquitetura e decisões](docs/architecture.md)
- [Eventos e contratos](docs/events.md)
- [SAGA e estados](docs/saga.md)
- [Plano de implementação](docs/implementation-plan.md)
- [Progresso e continuidade](docs/progress.md)
- [Orientações aos agentes](AGENTS.md)
- [Aplicações](apps/README.md)
- [Infraestrutura](infra/README.md)
- [Scripts](scripts/README.md)

## Execução e validação

Com Python 3, na raiz do monorepo:

```sh
python3 scripts/scaffold.py --all
python3 scripts/scaffold.py --app order --apply
python3 scripts/scaffold.py --all --check
python3 -m unittest discover -s scripts/tests -p 'test_*.py' -v
```

Sem --apply, o gerador apenas simula. Para gerar todas as estruturas ausentes, usar --all --apply. Arquivos existentes são preservados. O check verifica estrutura; os testes verificam o gerador, não o funcionamento das aplicações.

Ainda não há setup do ambiente, build ou testes das aplicações. Cada fase terá validação proporcional, com foco em transições, concorrência, compensação, duplicidade, recuperação e avaliação da IA.

## Uso público

Usar dados fictícios e credenciais locais de demonstração. Não versionar segredos, dados pessoais, dumps sensíveis ou modelos pesados. Documentar origem e licença de datasets. O projeto usa a [licença MIT](LICENSE), escolhida pelo responsável ao criar o repositório no GitHub.
