# Scripts

## Gerador estrutural disponível

Usar Python 3 na raiz do projeto, sem dependências adicionais:

```sh
python3 scripts/scaffold.py --all
python3 scripts/scaffold.py --app order --apply
python3 scripts/scaffold.py --all --apply
python3 scripts/scaffold.py --all --check
python3 -m unittest discover -s scripts/tests -p 'test_*.py' -v
```

Padrão: simulação. --apply cria apenas arquivos ausentes; --check retorna erro se a estrutura estiver incompleta. README e AGENTS existentes nunca são sobrescritos. Catálogo e templates ficam em scripts/scaffolds/.

O gerador recusa symlinks e caminhos inválidos nos destinos gerenciados. Executar em workspace local sem mutações concorrentes. Não instala frameworks, não baixa código nem inicializa Git. O check não valida arquitetura por imports ou execução.

Regras detalhadas: [SCAFFOLD](../ia-context/SCAFFOLD.md).

## Setup futuro

Planejar setup reproduzível e idempotente, verificação das dependências, início/parada da infraestrutura e carga de dados fictícios. Documentar comandos somente quando implementados.

Reset destrutivo é separado do setup e deve exigir intenção explícita. Não carregar credenciais pessoais nem imprimir variáveis sensíveis.
