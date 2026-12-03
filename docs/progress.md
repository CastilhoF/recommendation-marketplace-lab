# Progresso e continuidade

## 2026-12-03 — Publicação inicial concluída

Repositório público: https://github.com/CastilhoF/recommendation-marketplace-lab, branch main.

O usuário criou o repositório e a integração GitHub publicou o projeto. A licença MIT original do repositório foi restaurada após a primeira publicação, sem alterar seu texto. O conteúdo final contém 194 arquivos versionados. O commit inicial local permanece preservado durante o alinhamento do histórico com os commits criados pela integração.

Mapa pessoal e credenciais ficaram fora da publicação. A licença foi escolhida pelo usuário na criação do repositório; nenhuma funcionalidade adicional foi criada. Git/CLI continuam sem resolução de github.com neste ambiente; o conteúdo foi enviado pela integração.

## 2026-12-03 — Preparação da publicação inicial

Autorizado criar repositório público pessoal CastilhoF/recommendation-marketplace-lab e publicar o projeto. Git local inicializado em main usando a identidade já configurada.

Verificações repetidas: oito testes aprovados, 147/147 arquivos estruturais e 111 links locais válidos. Mapa pessoal permanece ignorado. Nenhuma licença selecionada automaticamente.

Publicação remota pendente: a CLI não consegue conectar a api.github.com, inclusive com a autenticação indicada no mapa pessoal. A integração confirma a conta, mas não possui operação de criação de repositório. Não registrar publicação como concluída antes de verificar o remoto.

## 2026-12-03 — Modelo inicial do marketplace

Documentado em docs/domain-model.md:
- Quatro diagramas de classes: Commerce, Order, Inventory e Payment.
- 14 classes nos diagramas e dez relações locais com cardinalidades.
- Invoice, InvoiceLine e Notification descritos em tabela.
- Value objects, snapshots, agregados, referências externas e invariantes de dinheiro/estoque.
- Premissas propostas: carrinho autenticado, categoria principal, sem variantes e estorno integral único.
- Pendências explícitas: protocolo de submissão/conversão do carrinho, preço/versão e transições concorrentes da SAGA.

Validação: referências das relações apontam para classes declaradas; cardinalidades presentes, chaves balanceadas e 111 links locais resolvidos. Renderização Mermaid não executada nesta sessão; verificação estrutural não equivale a validar diagramas com um parser Mermaid.

Sem código de entidades, ORM ou migrations gerados. Próximo incremento: revisar premissas e detalhar casos de uso e máquinas de estado.

## 2026-12-03 — Contexto de IA e scaffolds em Clean Architecture

Implementado:
- .ia/ para tarefa ativa, templates e handoff; ia-context/ para leitura roteada e padrões duráveis.
- .agents/ com perfis de backend, frontend, recomendação e revisão. Não foram instaladas skills nem iniciados agentes.
- Catálogo e templates locais de três perfis: NestJS, Python/Recommendation e Next.js/Storefront.
- Gerador estrutural scripts/scaffold.py, sem dependências extras, com simulação, criação exclusiva e check.
- Estrutura de camadas, testes reservados, README e AGENTS locais nas oito aplicações.
- Gitignore adaptado do Hub Fight, preservando apps e contexto público neste monorepo.

Validação:
- Oito testes do gerador aprovados: idempotência, preservação, perfis, aplicação inválida, traversal, symlinks e conflito de tipo.
- Check: 147/147 arquivos esperados. Segunda aplicação criou zero e preservou 147 arquivos.
- 105 links Markdown locais válidos, blocos fechados e ausência de whitespace final nos Markdown.
- 31 cenários de gitignore conferidos em repositório temporário isolado; o projeto permanece sem Git inicializado.

Limites:
- Scaffold estrutural, sem código de produto, dependências, servidores ou build das aplicações.
- Perfis não equivalem à descoberta automática de ferramentas no Zed.
- Gitignore é filtro de versionamento, não auditoria de segredos.

Próximo incremento: detalhar máquinas de estado e eventos de falha/compensação, depois selecionar versões e implementar o ambiente local.

## 2026-12-03 — Estrutura inicial

Implementado:
- README e orientações aos agentes.
- Arquitetura, eventos, SAGA e plano de implementação.
- Diretórios reservados para aplicações, contratos, infraestrutura e scripts.
- Regras de exclusão de segredos, caches e artefatos locais.

Ainda não implementado:
- Serviços e frontend.
- Docker Compose, setup e dependências.
- Schemas executáveis, migrações e testes de aplicações.
- Modelo neural, treinamento e busca Qdrant.

Decisões firmadas:
- Next.js, NestJS e Python; PostgreSQL, Qdrant e Kafka.
- Coreografia com tópico de checkout compartilhado e grupos independentes.
- Comportamento em tópico separado.
- OrderConfirmed como pivot de negócio.
- Pagamento e documento demonstrativos; catálogo único.
- Histórico próprio para Recommendation e treino inicial manual em lote.

Próximo passo:
Detalhar estados, pré-condições, eventos de falha e compensação, prazos e resolução de corridas. Depois escolher versões, gerenciadores e ferramentas para o ambiente local.

Validação desta entrega:
- 20 arquivos presentes e 8 diretórios de aplicações conferidos.
- 12 links locais da documentação resolvidos e blocos Markdown fechados.
- Não há build ou testes funcionais para executar nesta fase.
