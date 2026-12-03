# Plano de implementação

O objetivo é aprender em incrementos executáveis. Somente a estrutura documental está concluída; as fases funcionais abaixo estão pendentes.

| Fase | Entrega | Critério de conclusão |
| --- | --- | --- |
| 1 | Contratos e estados detalhados | Percorrer sucesso, recusa, resultado desconhecido e compensação com responsáveis definidos |
| 2 | Compose e produtor/consumidor | Publicar, consumir e reiniciar com instruções reproduzíveis |
| 3 | Experimento de IA | Explicar entradas, alvo, loss, transformações e comparação com baseline |
| 4 | Commerce e Storefront | Navegar, autenticar, montar carrinho e criar pedido pendente |
| 5 | Order e Inventory confiáveis | Reentrega e reinício não duplicam reservas |
| 6 | Sucesso com Payment simulado | Uma compra termina com uma cobrança e uma baixa |
| 7 | Falhas e compensações | Reproduzir casos de docs/saga.md e verificar estado consistente |
| 8 | Invoice e Notification | Reinício conclui trabalhos pendentes sem duplicar |
| 9 | Histórico comportamental | Reconstruir uma sessão e compra sem depender da retenção Kafka |
| 10 | Two-Tower e Qdrant | Personalizar, filtrar elegibilidade e aplicar fallback |
| 11 | Avaliação e demonstração | Métricas contra baseline e execução pública documentada |

## Estratégia de aprendizado

Começar o experimento neural cedo, com dados fictícios e pontuação direta dos produtos. Integrar a busca vetorial depois. Registrar hipóteses, resultados e limitações.

Treinamento inicial manual em lote. Separação temporal de treino/teste e transformações ajustadas no treino. Dados sintéticos comprovam o pipeline, não relevância para usuários reais.

## Verificação

Priorizar regras e falhas reais: concorrência da última unidade, eventos repetidos, commit sem publicação imediata, resultado desconhecido, expiração e falhas pós-pivot. Não criar testes que apenas espelhem o código.

Testar cada incremento com os checks disponíveis e registrar o resultado. Não afirmar testes de aplicações antes de elas existirem.

## Primeira tarefa de implementação

Detalhar as transições e os contratos de falha/compensação. Depois selecionar versões e ferramentas para o ambiente local. Este plano não autoriza execução automática de todas as etapas.
