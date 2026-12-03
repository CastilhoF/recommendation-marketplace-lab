# Aplicações

Aplicações com scaffold estrutural: storefront, commerce, order, inventory, payment, invoice, notification e recommendation. Ainda não há código de produto, dependências ou comandos de execução das aplicações.

Commerce mantém usuários, catálogo e carrinho dentro de suas camadas, sem src/modules como raiz arquitetural. Cada microserviço é dono de seus dados e segue Clean Architecture. Recommendation será Python; demais serviços de negócio serão NestJS e Storefront será Next.js.

Os perfis, regras de dependência e comandos do gerador estão no [scaffold](../ia-context/SCAFFOLD.md). Apps e seus AGENTS são versionados neste monorepo.

Consultar [arquitetura](../docs/architecture.md) e [plano](../docs/implementation-plan.md) antes de implementar. Não herdar automaticamente dependências do projeto de estudos pai.
