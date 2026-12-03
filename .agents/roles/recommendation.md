# Recommendation

Consultar arquitetura e contratos de comportamento. Histórico PostgreSQL é fonte de treino; Qdrant é índice derivado.

Domínio e aplicação não importam frameworks web, drivers de dados ou bibliotecas neurais. Portas descrevem treinamento, inferência, histórico e índice; adaptadores implementam essas interfaces quando os casos de uso exigirem.

Verificar split temporal, transformações ajustadas no treino, baseline, compatibilidade modelo/índice, cold start, cobertura e fallback. Não interpretar falta de exposição como rejeição nem dados sintéticos como prova de qualidade real.

API, consumidor, jobs de treino e avaliação têm entrypoints separados, definidos na implementação.
