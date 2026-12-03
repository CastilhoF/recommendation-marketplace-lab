# Infraestrutura local

Ainda não há configuração executável.

Primeiro incremento previsto: Docker Compose com PostgreSQL e Kafka. Adicionar Qdrant quando iniciar busca vetorial. Usar volumes persistentes, healthchecks, versões fixadas e bancos/credenciais isolados por serviço.

Configuração de desenvolvimento deve usar credenciais fictícias documentadas em .env.example quando as variáveis forem definidas. Setup padrão não deve apagar volumes.

Planejar tópicos de checkout e comportamento, grupos independentes e políticas de retenção/partições. Não apresentar uma instância Kafka local como topologia resiliente de produção.
