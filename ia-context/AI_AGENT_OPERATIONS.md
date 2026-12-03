# Operação e continuidade

## Estado

.ia/current-task.md é o registro principal. Usar o template para objetivo, aceite, escopo, alterações preexistentes, evidências, plano, validação e próxima ação. Diferenciar fatos, hipóteses e bloqueios.

Atualizar após descoberta relevante, etapa concluída, validação ou bloqueio. Manter preferencialmente até 80 linhas, sem perder informação necessária. Código e arquivos atuais prevalecem sobre registro desatualizado.

## Transferência

Handoff curto aponta para o registro ativo com mesmo ID, estado e próxima ação. Antes de retomar, conferir arquivos e, se houver Git, branch, HEAD e diff. Se Git não existir, registrar isso sem inicializá-lo.

Não criar commits, push, stash, reset ou branches por consequência automática de handoff. Não iniciar agentes paralelos automaticamente. Um responsável por fronteira de edição.

## Conclusão

Cumprir aceite, registrar checks efetivos e limitações. Estado final: “Sem pacote ativo registrado”. Handoff aponta somente para continuidade real; próximos incrementos planejados ficam em docs/progress.md.

Não versionar segredos, dados pessoais, históricos de conversa ou logs nos registros. Configurações pessoais ficam fora do conteúdo público; seu mapa opcional é ignorado.
