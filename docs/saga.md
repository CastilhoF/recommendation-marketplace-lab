# SAGA, estados e recuperação

Status: desenho inicial. As máquinas de estado abaixo são rascunhos e exigem detalhamento de concorrência, timeout e falhas antes da implementação.

## Classificação das etapas

| Operação | Tipo | Compensação antes do pivot |
| --- | --- | --- |
| Criar pedido pendente | Compensável | Cancelar pedido |
| Reservar estoque | Compensável | Liberar reserva |
| Capturar pagamento simulado | Compensável | Estornar pagamento |
| Efetivar baixa | Compensável | Repor estoque |
| Confirmar pedido | Pivot | Compromisso de concluir |
| Emitir documento demonstrativo | Retryable | Recuperar e concluir |
| Enviar confirmação | Retryable | Recuperar e concluir |

Não há expedição antes da confirmação. A possibilidade de estorno é uma premissa do simulador, não uma garantia universal de provedores. Compensação financeira é nova operação auditável.

Invoice e Notification consomem confirmação independentemente. Recommendation não faz parte da decisão de sucesso. Após o pivot, cancelamento do cliente é outro processo de negócio.

## Estados iniciais propostos

| Agregado | Estados a detalhar |
| --- | --- |
| Pedido | PENDING, CONFIRMED, CANCELLING, CANCELLED, REJECTED |
| Reserva | RESERVED, COMMITTED, RELEASED, EXPIRED, RESTORED |
| Pagamento | PENDING, UNKNOWN, CAPTURED, REJECTED, REFUND_PENDING, REFUNDED |
| Trabalho posterior | PENDING, PROCESSING, COMPLETED, NEEDS_ATTENTION |

Não usar esta tabela como máquina executável: definir transições, pré-condições, responsáveis e eventos no primeiro incremento. Um pedido não deve parecer totalmente cancelado quando compensações obrigatórias ainda estão pendentes.

## Casos obrigatórios

| Cenário | Comportamento esperado |
| --- | --- |
| Estoque insuficiente | Rejeitar sem cobrar |
| Pagamento recusado | Cancelar e liberar reserva |
| Resultado desconhecido | Reconciliar antes de decidir |
| Reserva expira durante pagamento | Resolver corrida; se não houver estoque, estornar |
| Falha definitiva antes do pivot após cobrança | Compensar dinheiro e estoque conforme os efeitos reais |
| Evento duplicado | Não repetir efeitos |
| Serviço reinicia após commit local | Retomar sem duplicar |
| Falha após confirmação | Recuperar tarefa posterior sem cancelar compra |
| Duas compras da última unidade | Reservar atomicamente sem estoque negativo |

## Recuperação coreografada

Cada participante possui seus prazos e responsabilidades persistidos. Não criar um controlador que comande todas as etapas. Um painel de progresso pode observar sem orquestrar.

Retry de infraestrutura e recusa de negócio são distintos. Backoff é para falhas transitórias. Falha permanente exige reparação ou intervenção. DLQ conserva a demanda de recuperação, não conclui a compra.

Outbox e deduplicação são necessárias em cada transação local pertinente. Pagamento/estorno exigem chave de idempotência e reconciliação independente do eventId. Compensações também precisam ser idempotentes.

## Pendências antes do código

Definir eventos de cancelamento/compensação e quem os publica, critérios do pivot, controle de versões/locks, resolução de eventos tardios, política de timeout e definição de conclusão da compensação. Não presumir que uma sequência de eventos resolve essas corridas automaticamente.
