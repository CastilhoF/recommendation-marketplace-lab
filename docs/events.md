# Eventos e contratos

Status: contrato inicial proposto. Schemas executáveis e eventos completos de falha ainda serão detalhados.

## Transporte

| Fluxo | Tópico | Chave |
| --- | --- | --- |
| Checkout | commerce.checkout.events.v1 | orderId |
| Comportamento | commerce.behavior.events.v1 | userId ou sessionId, política a definir |

Grupos de checkout: order-checkout, inventory-checkout, payment-checkout, invoice-checkout, notification-checkout e recommendation-checkout. Recommendation terá grupo próprio para comportamento.

Cada grupo lê independentemente. Instâncias dentro do grupo distribuem partições. Todos os participantes leem o tópico e filtram localmente. Eventos conhecidos sem interesse local não bloqueiam o offset. Mensagem inválida ou schema incompatível requer política explícita.

## Envelope de checkout

```json
{
  "eventId": "uuid-do-evento",
  "eventType": "InventoryReserved",
  "schemaVersion": 1,
  "sagaId": "uuid-da-compra",
  "orderId": "uuid-do-pedido",
  "correlationId": "uuid-da-correlacao",
  "causationId": "uuid-do-evento-causador",
  "occurredAt": "2026-12-03T12:00:00Z",
  "data": {
    "reservationId": "uuid-da-reserva"
  }
}
```

Identificadores opacos, timestamp UTC e eventId estável nas reentregas do mesmo evento. causationId pode ser nulo no início. schemaVersion é independente da versão do tópico. Mudanças incompatíveis precisam de estratégia de migração.

## Sucesso

| Evento | Produtor | Interessados iniciais |
| --- | --- | --- |
| OrderCreated | Order | Inventory |
| InventoryReserved | Inventory | Payment |
| PaymentCaptured | Payment | Inventory |
| InventoryCommitted | Inventory | Order |
| OrderConfirmed | Order | Invoice, Notification, Recommendation |
| InvoiceIssued | Invoice | Notification, se necessário anexar documento |
| NotificationSent | Notification | Observabilidade |

## Falhas e compensações a especificar

InventoryRejected, PaymentRejected, InventoryCommitFailed, OrderCancelled, InventoryReleased, InventoryRestored e PaymentRefunded são nomes iniciais propostos. Antes de programar, definir payload, produtor, consumidores, pré-condições e transições de cada um.

Pagamento desconhecido não é PaymentRejected. A reconciliação precisa de estado e contrato próprios. Falha técnica transitória não deve ser publicada como recusa definitiva de negócio.

## Comportamento

ProductImpression, ProductViewed, SearchPerformed, ProductAddedToCart e ProductRemovedFromCart. Definir envelope com identidade de usuário/sessão, contexto, instante e payload específico; não exigir orderId de um clique.

Resultados de compras vêm do backend. Cancelamento/devolução após confirmação pertence a fluxo futuro próprio.

## Confiabilidade

Outbox pode republicar. Consumidor deduplica por consumidor/eventId e grava seu efeito com a deduplicação e próxima Outbox atomicamente. Confirmar offsets somente após resultado durável, preservando registros anteriores não resolvidos na partição.

Chave estável garante localização e ordem registrada na partição, não causalidade global nem ausência de eventos atrasados. Não redimensionar partições sem avaliar esse efeito.

Reprocessamento de dados para IA deve usar o histórico próprio, sem disparar cobranças ou notificações novamente. Tópicos auxiliares e política de recuperação serão definidos em etapa própria.
