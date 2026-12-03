# Modelo de domínio do marketplace

Status: proposta inicial de classes e relacionamentos, sem código, ORM ou migrations. Complementa a [arquitetura](architecture.md), a [SAGA](saga.md) e os [eventos](events.md).

## Premissas desta proposta

- Catálogo único, sem vendedores independentes, variantes de produto, split, cupons, frete ou impostos na primeira versão.
- Um SKU identifica um produto vendável. Um produto pertence a uma categoria principal; categoria pode existir sem produtos.
- Visitante navega e gera interações de sessão. Carrinho persistido e checkout exigem usuário autenticado; carrinho anônimo e merge ficam fora desta proposta inicial.
- Um usuário pode ter histórico de carrinhos, mas no máximo um ACTIVE. Carrinho pode estar vazio; pedido nasce com pelo menos um item.
- Mesmo produto aparece no máximo uma vez por carrinho ou pedido; quantidades são agregadas.
- Moeda única inicialmente BRL. Dinheiro usa unidades mínimas inteiras, nunca ponto flutuante binário.
- Não há estoque dentro de Product nem cobrança dentro de Order: cada serviço é dono de suas regras.
- Falhas de Invoice, Notification ou Recommendation não desfazem automaticamente um pedido confirmado.

Estas escolhas simplificam a modelagem inicial e podem ser revistas antes da implementação. Os estados continuam propostas; este documento não substitui o detalhamento das máquinas de estado.

## Notação e limites

Os diagramas mostram classes de domínio, cardinalidades e alguns comportamentos, não tabelas definitivas ou DTOs públicos. Atributos de estado não significam setters livres.

- Composição: o filho pertence ao ciclo de vida do agregado; não implica exclusão em cascata automática no banco.
- Associação local: relacionamento entre entidades do mesmo serviço, podendo resultar em FK na persistência.
- Referência externa: ID de objeto de outro serviço; não é FK entre bancos nem importação de sua classe de domínio.
- Snapshot: value object imutável com dados copiados na compra; preserva histórico sem depender do estado atual da origem.

## 1. Commerce — usuários, catálogo e carrinho

```mermaid
classDiagram
    direction TB
    class User {
        +UUID id
        +String name
        +Email email
        +UserStatus status
        +Instant createdAt
        +activate()
        +disable()
    }
    class Category {
        +UUID id
        +String name
        +String slug
        +Boolean active
        +rename(name)
        +deactivate()
    }
    class Product {
        +UUID id
        +UUID categoryId
        +String sku
        +String name
        +String description
        +Money price
        +ProductStatus status
        +Integer version
        +changePrice(price)
        +activate()
        +archive()
    }
    class Cart {
        +UUID id
        +UUID userId
        +CartStatus status
        +Integer version
        +Instant updatedAt
        +addItem(productId, quantity)
        +changeQuantity(productId, quantity)
        +removeItem(productId)
        +markConverted(orderId)
    }
    class CartItem {
        +UUID id
        +UUID productId
        +PositiveQuantity quantity
        +Instant addedAt
        +changeQuantity(quantity)
    }
    User "1" --> "0..*" Cart : possui
    Cart "1" *-- "0..*" CartItem : contem
    Product "1" <-- "0..*" CartItem : referencia
    Category "1" <-- "0..*" Product : classifica
```

### Cardinalidades e regras

| Relação | Regra |
| --- | --- |
| User → Cart | Um usuário tem zero ou vários carrinhos no histórico; no máximo um ACTIVE |
| Cart → CartItem | Um carrinho tem zero ou vários itens; alteração ocorre pelo agregado Cart |
| CartItem → Product | Um item aponta para exatamente um produto; produto pode estar em vários carrinhos |
| Category → Product | Uma categoria tem zero ou vários produtos; cada produto tem uma categoria principal |
| Cart → Order | Relação lógica por sourceCartId no Order; sem FK entre serviços |

Cart e CartItem não possuem preço definitivo. A tela consulta o catálogo; o checkout obtém valores confiáveis no backend e registra os snapshots no Order. Preço visto antes não é promessa de preço na compra.

CartItem guarda productId, não uma instância completa de Product. A associação no diagrama não obriga carregar todos os produtos para alterar uma quantidade.

Product não tem stockQuantity: disponibilidade pertence a Inventory. Versão do produto permite identificar alterações de catálogo e snapshots; o protocolo de validação de preço será detalhado no caso de uso de checkout.

User contém identidade de negócio. Password, token e session não são atributos públicos desse modelo. Credenciais e autenticação serão modeladas após escolher a estratégia; se houver senha local, persistir somente hash adequado e nunca enviar credenciais nos eventos.

Email e SKU precisam de política de unicidade. Proposta: email canônico e único; SKU único e estável. Nome de produto não precisa ser único. Slug de categoria é único.

Arquivar é preferível a excluir produto referenciado. Produto arquivado ou categoria inativa não é elegível para nova compra. Carrinho antigo pode conter item indisponível, que deve ser sinalizado e barrado no checkout.

## 2. Order — pedido e fotografia da compra

```mermaid
classDiagram
    direction TB
    class Order {
        +UUID id
        +UUID userId
        +UUID sourceCartId
        +UUID sagaId
        +String checkoutKey
        +OrderStatus status
        +Money total
        +Integer version
        +Instant createdAt
        +Instant confirmedAt
        +confirm()
        +beginCancellation()
        +completeCancellation()
    }
    class OrderItem {
        +UUID id
        +UUID productId
        +PositiveQuantity quantity
        +Money unitPrice
        +Money subtotal()
    }
    class ProductSnapshot {
        +String sku
        +String name
        +UUID categoryId
        +Integer catalogVersion
    }
    class CustomerSnapshot {
        +String name
        +Email email
    }
    Order "1" *-- "1..*" OrderItem : contem
    OrderItem "1" *-- "1" ProductSnapshot : preserva
    Order "1" *-- "1" CustomerSnapshot : preserva
```

Order é a raiz do agregado; OrderItem é entidade interna. ProductSnapshot e CustomerSnapshot são value objects sem identidade própria.

userId, sourceCartId e productId referenciam Commerce logicamente, sem acesso direto ao banco dele. Snapshots chegam por contratos de aplicação confiáveis, não por valores enviados livremente pelo navegador.

No escopo inicial, subtotal = unitPrice × quantity; total = soma dos subtotais. Todos os valores usam a mesma moeda. Nenhuma alteração posterior no catálogo recalcula pedido existente.

confirmedAt é opcional até confirmação. Pedido só confirma após evidência de baixa de estoque e pagamento capturado, segundo seu estado local. Resolução de timeout, cancelamento tardio e concorrência com a confirmação precisa de contrato específico.

checkoutKey é uma chave de idempotência de negócio, única por usuário. Repetir a mesma solicitação retorna o mesmo pedido; reusar a chave com itens diferentes é conflito. Ela não substitui eventId ou idempotência do pagamento.

Para a primeira versão, propor um pedido por sourceCartId. Checkout congela a seleção daquele carrinho com uma versão; como coordenar submissão, bloqueio/retomada e conversão do carrinho entre Commerce e Order ainda será detalhado. Não marcar Cart como convertido apenas porque o usuário clicou no botão.

Carrinho e pedido não são o mesmo objeto. Falha na compra não apaga o histórico; uma nova tentativa legítima pode criar outro carrinho com itens copiados e uma nova chave, conforme a regra futura.

## 3. Inventory — saldo e reserva

```mermaid
classDiagram
    direction TB
    class StockItem {
        +UUID id
        +UUID productId
        +Integer onHand
        +Integer reserved
        +Integer version
        +Integer available()
    }
    class InventoryReservation {
        +UUID id
        +UUID orderId
        +UUID sagaId
        +ReservationStatus status
        +Instant expiresAt
        +reserve()
        +commit()
        +release()
        +expire()
        +restore()
    }
    class ReservationItem {
        +UUID id
        +UUID stockItemId
        +PositiveQuantity quantity
    }
    InventoryReservation "1" *-- "1..*" ReservationItem : contem
    StockItem "1" <-- "0..*" ReservationItem : reserva
```

StockItem é raiz do saldo de um produto; productId é único localmente e referencia o catálogo externamente. Pode existir produto ainda sem saldo criado, portanto o vínculo lógico Product → StockItem é 1 para 0..1; ausência significa indisponível.

InventoryReservation é outra raiz; orderId é único nesta proposta. Reprocessar o mesmo pedido não cria nova reserva. Todos os itens são reservados em uma transação local ou nenhum é reservado.

Invariantes: onHand ≥ 0, reserved ≥ 0, reserved ≤ onHand e available = onHand − reserved.

| Operação | Efeito sobre saldo por item |
| --- | --- |
| Reservar q | reserved += q, se available ≥ q |
| Efetivar q | onHand -= q e reserved -= q |
| Liberar ou expirar reserva | reserved -= q, sem alterar onHand |
| Repor baixa compensada | onHand += q, sem recriar reserva |

Cada efeito só ocorre uma vez por transição válida. Liberação após COMMITTED não é a operação correta; precisa reposição. Expiração só pode vencer uma reserva ainda elegível, com controle de concorrência. Receber pagamento após expiração exige reconciliação; não efetivar uma reserva inexistente.

## 4. Payment — pagamento e estorno

```mermaid
classDiagram
    direction TB
    class Payment {
        +UUID id
        +UUID orderId
        +Money amount
        +PaymentStatus status
        +String idempotencyKey
        +String providerReference
        +Instant capturedAt
        +capture()
        +markUnknown()
        +reconcile()
    }
    class Refund {
        +UUID id
        +Money amount
        +RefundStatus status
        +String idempotencyKey
        +String providerReference
        +Instant refundedAt
        +complete()
    }
    Payment "1" *-- "0..1" Refund : compensa
```

Um pagamento lógico por pedido nesta versão, com orderId único. Tentativas técnicas e reconciliação reutilizam a mesma identidade de operação. Retry não cria outra cobrança.

Refund é entidade interna de Payment: apenas um estorno integral nesta proposta. Estornos parciais e múltiplos ficam fora do escopo inicial. Referências do provedor e timestamps de sucesso são opcionais antes de sua ocorrência.

Payment recebe valores do snapshot confiável de Order, não recalcula o catálogo. amount do estorno integral corresponde ao valor capturado. Resultado desconhecido não é recusa: consultar o simulador/provedor antes de decidir ou repetir.

## 5. Invoice e Notification

| Classe | Serviço | Campos essenciais | Unicidade e regra |
| --- | --- | --- | --- |
| Invoice | Invoice | id, orderId, status, total, number, issuedAt | Um documento demonstrativo por pedido; number/issuedAt opcionais até emissão |
| InvoiceLine | Invoice | id, skuSnapshot, nameSnapshot, quantity, unitPrice | Invoice contém 1..* linhas copiadas da confirmação |
| Notification | Notification | id, orderId, type, channel, recipientSnapshot, status, attemptCount, sentAt | Uma intenção por orderId + type + channel; retries não criam nova intenção |

InvoiceLine pertence ao agregado Invoice. Não importar OrderItem como entidade compartilhada: o serviço possui seu próprio modelo e mapeia o contrato recebido.

Notification de confirmação e Notification com documento são tipos distintos. O status de entrega real depende do simulador/provedor; aumentar tentativas não comprova envio. Não armazenar dados de cartão.

## 6. Relações entre serviços

Estas cardinalidades são regras lógicas iniciais, não constraints entre bancos:

| Origem | Destino | Cardinalidade | Referência |
| --- | --- | --- | --- |
| User em Commerce | Order | 1 → 0..* | Order.userId |
| Cart em Commerce | Order | 1 → 0..1 | Order.sourceCartId, proposta de primeira versão |
| Product em Commerce | OrderItem | 1 → 0..* | OrderItem.productId + snapshot |
| Product em Commerce | StockItem | 1 → 0..1 | StockItem.productId |
| Order | InventoryReservation | 1 → 0..1 | InventoryReservation.orderId |
| Order | Payment | 1 → 0..1 | Payment.orderId |
| Order | Invoice | 1 → 0..1 | Invoice.orderId |
| Order | Notification | 1 → 0..* | Notification.orderId |

Zero é importante: pedido recém-criado ainda pode não ter reserva ou pagamento; pedido rejeitado por estoque pode nunca ter ambos.

Não existe uma entidade global de SAGA que controle todos os participantes. sagaId e orderId conectam os estados locais. OutboxMessage e ProcessedEvent são registros técnicos de infraestrutura por serviço, não entidades centrais do marketplace.

## 7. Value objects e tipos

| Tipo | Regras |
| --- | --- |
| Money | amountMinor inteiro não negativo e currency; operações somente entre mesma moeda; verificar limites e overflow |
| Email | Formato e canonicalização consistentes; política de unicidade pertence ao caso de uso/persistência |
| PositiveQuantity | Inteiro estritamente positivo e dentro do limite de compra definido |
| ProductSnapshot | SKU, nome, categoria e versão copiados na compra |
| CustomerSnapshot | Nome e email necessários ao documento/notificação, sem credenciais |
| Instant | Instante UTC; exibição local é responsabilidade da apresentação |

Money como value object local pode existir em mais de um serviço sem importar código de domínio entre eles. Compartilhar apenas representação serializada no contrato. No banco, escolher tipos e constraints adequados ao mapeamento posterior; diagramas não escolhem ORM.

## 8. Agregados e fronteiras transacionais

| Serviço | Raízes de agregado iniciais |
| --- | --- |
| Commerce | User, Category, Product e Cart |
| Order | Order |
| Inventory | StockItem e InventoryReservation |
| Payment | Payment |
| Invoice | Invoice |
| Notification | Notification |

CartItem, OrderItem, ReservationItem, Refund e InvoiceLine são entidades internas, alteradas pelas respectivas raízes. Não criar um repositório público para cada classe automaticamente. Reserva e saldos podem precisar da mesma transação PostgreSQL, locks em ordem estável e uma porta de unidade de trabalho.

## Próximo passo

Revisar as premissas e detalhar os casos de uso: cadastro, manutenção do catálogo, adição ao carrinho e submissão do checkout. Especificar o protocolo de preço/versão, as máquinas de estado e os eventos de falha/compensação antes de criar migrations.

A modelagem de interações, dataset, embeddings e versões da rede será feita em documento próprio; não colocar esses registros dentro de User ou Product por conveniência.
