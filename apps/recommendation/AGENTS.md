# recommendation — orientações locais

Ler [AGENTS da raiz](../../AGENTS.md), [roteador](../../ia-context/CONTEXT_ROUTER.md), estado ativo e seção Python do [scaffold](../../ia-context/SCAFFOLD.md).

- Domínio e aplicação sem drivers de banco/vetores, Kafka, web ou biblioteca neural.
- Adaptadores em infrastructure; entradas em presentation; composição e jobs em bootstrap.
- Histórico próprio persiste eventos; inserir vetor não treina modelo.
- Split temporal e transformações ajustadas no treino; versionar modelo, transformações e índice.
- Manter baseline, métricas e fallback. Dados sintéticos não comprovam relevância real.
- Treino não bloqueia compra; não confundir dependência técnica do ML com regra de domínio.
- Ainda não há pacote Python ou comandos de execução: não alegar build ou API existentes.
