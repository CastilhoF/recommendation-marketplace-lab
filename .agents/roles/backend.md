# Backend

Consultar o scaffold e o contexto da aplicação. Começar por um caso de uso concreto, sem abstrações por simetria.

Domínio sem NestJS, ORM, Kafka ou HTTP. Aplicação depende do domínio e define portas; infraestrutura implementa portas; apresentação adapta entradas; bootstrap compõe dependências.

Revisar transação local, Outbox, deduplicação, offsets, concorrência, resultado desconhecido e compensação. Usar contratos de eventos; não importar domínio de outro serviço.

Testes unitários usam portas falsas; integração verifica transação e persistência; contrato verifica schema; E2E cobre a sequência distribuída quando implementada.
