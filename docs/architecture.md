# Arquitetura e decisões

Status: arquitetura proposta, com scaffolds estruturais gerados; sem serviços funcionais implementados.

## Componentes

Storefront acessa APIs de Commerce, Order e Recommendation. Uma camada BFF poderá ser avaliada na implementação; ainda não foi definida.

Commerce agrupa usuários, catálogo e carrinho. Order, Inventory, Payment, Invoice e Notification são processos distintos. Recommendation contém ingestão de histórico, preparação, treinamento e inferência, podendo executar esses trabalhos em processos separados sem criar novos domínios.

Cada backend segue Clean Architecture por aplicação: domínio, aplicação, infraestrutura, apresentação e bootstrap. Não há monólito modular abrangendo esses serviços nem convenção src/modules por feature. Módulos Nest ficam na composição técnica. Organização detalhada e regras de importação estão no [scaffold](../ia-context/SCAFFOLD.md).

## Persistência

Classes, cardinalidades, snapshots e fronteiras de agregado estão na proposta de [modelo de domínio](domain-model.md). Relações entre serviços são referências por ID e eventos, sem FKs entre seus bancos.

PostgreSQL é a fonte dos dados de negócio e do histórico de interações. Uma instância local pode hospedar vários bancos, com credenciais exclusivas por serviço. Cada participante mantém Outbox e deduplicação onde necessário.

Kafka mantém eventos conforme sua retenção, mas não é a única fonte do dataset. Qdrant é um índice derivado e reconstruível dos embeddings. Modelo, transformações e índice precisam de versões compatíveis.

## Coordenação

Um tópico de checkout com grupos independentes e filtro local por tipo. Não há coordenador central. Observabilidade pode reconstruir a trajetória da SAGA sem decidir suas ações.

Cliques e buscas ficam em tópico separado para isolar o fluxo comportamental do checkout. Recommendation consome compras e comportamento independentemente.

## IA

Eventos → histórico → preparação → treino → modelo e embeddings → Qdrant → recuperação e ordenação → validação de elegibilidade → frontend.

Primeiro: baseline e experimento pequeno sem depender da busca vetorial. Depois: Two-Tower com representações compatíveis de usuário e produto. Treinamento em lote, inicialmente manual. Avaliação temporal contra baseline.

Fallback para usuários sem histórico, poucos candidatos ou falha. A consulta recomendada não autoriza estoque ou preço no checkout.

## Fora da primeira versão

Múltiplos vendedores, split, comissões, expedição, fiscal real, cobrança real, Kubernetes e automações de treinamento em produção.

## Decisões pendentes

- Versões e gerenciadores de pacotes.
- Framework Python e biblioteca neural.
- ORM, migrações e autenticação.
- Dimensão dos embeddings e métrica de similaridade.
- Retenção, partições, retries e DLQs.
- Prazos de reserva, reconciliação e definição de abandono.
- Persistência/versionamento dos artefatos e licença.

Registrar decisões futuras com contexto, escolha, motivo e consequências. Não tratar estas pendências como escolhas já aprovadas.
