# Scaffold das aplicações

Status: scaffold estrutural gerado, sem código de produto, dependências ou aplicações executáveis.

## Organização e fonte de verdade

O catálogo executável está em [catalog.json](../scripts/scaffolds/catalog.json), os textos por perfil em scripts/scaffolds/ e o gerador em [scaffold.py](../scripts/scaffold.py).

- apps/: código versionado neste monorepo, sem clones ou Git independentes.
- packages/event-contracts/: contratos interoperáveis; não compartilhar entidades de domínio.
- .ia/: estado de tarefa e continuidade, sem regras permanentes duplicadas.
- .agents/: perfis de trabalho, sem skills instaladas ou execução automática.
- ia-context/: contexto permanente e roteamento.
- docs/: especificações de produto, SAGA e decisões.
- infra/: serviços locais; scripts/: automação.

O Hub Fight ignora checkouts em apps/ porque funciona como integrador. Aqui apps/ e contextos públicos são versionados. Não copiar regras de branches, tokens, Stripe, OCI ou mobile daquele ambiente.

## NestJS — seis serviços

Commerce, Order, Inventory, Payment, Invoice e Notification usam o perfil nest-service:

| Diretório | Responsabilidade |
| --- | --- |
| src/domain/entities, value-objects, events | Regras e invariantes sem dependências de frameworks |
| src/application/use-cases | Casos de uso que dependem do domínio |
| src/application/ports | Interfaces exigidas pelos casos de uso |
| src/application/dtos | Entradas e saídas da aplicação, sem decorators de transporte |
| src/infrastructure/persistence | Adaptadores PostgreSQL, mapeamento e transações |
| src/infrastructure/messaging | Publicadores Kafka, Outbox e adaptação técnica |
| src/infrastructure/external-services | Provedores externos ou simuladores |
| src/infrastructure/config | Configuração de adaptadores |
| src/presentation/http | Controllers, validação HTTP e DTOs de transporte |
| src/presentation/kafka | Consumidores, envelope e dispatch por eventType |
| src/bootstrap | main, módulos Nest de composição e providers |
| tests/unit, integration, contract, e2e | Verificações por fronteira |

Domínio não importa NestJS, ORM, Kafka ou HTTP. Aplicação importa domínio e define portas; infraestrutura e apresentação dependem das interfaces internas. Bootstrap conecta implementações. Uma abstração de unidade de trabalho pode permitir efeito + Inbox/Outbox atômicos sem levar o driver ao caso de uso.

Não usar src/modules/<feature> como raiz arquitetural. Módulos Nest para injeção são composição técnica e não transformam o serviço em monólito modular. Commerce mantém seu escopo atual nas mesmas camadas. Criar classes, portas e providers somente quando necessários a um caso de uso.

Não impor HTTP a todo participante: os diretórios são pontos reservados; nem todos precisam ser usados. Outbox e consumer técnico ficam em infraestrutura; tradução do evento de entrada fica em apresentação; decisões de negócio ficam no caso de uso.

## Python — Recommendation

src/recommendation/ contém domain/, application/use_cases, application/ports, application/dtos, infrastructure/persistence, infrastructure/messaging, infrastructure/vector_store, infrastructure/ml, infrastructure/config, presentation/http, presentation/kafka e bootstrap/jobs.

Domínio e aplicação não importam driver SQL, Qdrant, Kafka, framework web ou TensorFlow/PyTorch. Adaptadores implementam portas necessárias. preprocessing treinável e modelo concreto ficam no adaptador ML; regras de preparação de negócio permanecem nas camadas internas apropriadas.

Entry points de API, consumidor e jobs de treino/avaliação serão implementados separadamente. O scaffold ainda não é um pacote Python instalável e não cria __init__.py ou pyproject.toml por inferência.

tests/ possui unit/, integration/, contract/ e e2e/. Dados de teste pequenos e sintéticos podem ficar em tests/fixtures/ e ser versionados. Datasets e modelos gerados ficam fora do código de domínio e são ignorados.

## Next.js — Storefront

src/app para rotas e composição; src/features para catálogo, autenticação, carrinho, checkout e recomendações; src/components para UI reutilizável; src/lib para integração técnica; public/ para assets.

tests/unit, integration e e2e reservam validação. Não aplicar camadas backend ao frontend. Estrutura não configura Next.js e não decide estratégias client/server antes da implementação.

## Geração segura

Na raiz do projeto:

```sh
python3 scripts/scaffold.py --all
python3 scripts/scaffold.py --app order
python3 scripts/scaffold.py --all --apply
python3 scripts/scaffold.py --all --check
python3 -m unittest discover -s scripts/tests -p 'test_*.py' -v
```

Sem --apply, o comando só descreve o plano. --apply cria diretórios, .gitkeep, README e AGENTS ausentes. Não sobrescreve arquivos, instala dependências, inicializa Git nem baixa templates. Recusa symlinks nos caminhos gerenciados e caminhos fora da raiz. --check verifica somente presença/tipo da estrutura, não imports, build ou regras de domínio.

Arquivos existentes não são sincronizados silenciosamente com o template. Ao mudar templates/catálogo, revisar migração manual das aplicações existentes, atualizar documentação e executar checks. Não usar --apply para mascarar uma divergência de arquitetura.
