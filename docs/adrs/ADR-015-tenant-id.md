# ADR-015 · Unificar os dados com escopo por tenant_id

- Status: Accepted
- Data: 2022-05-20
- supersedes: [ADR-003](ADR-003-schema-por-clinica.md)
- depends on: [ADR-014](ADR-014-protecao-de-campos.md)
- amends: [ADR-011](ADR-011-tokens-sanctum.md)
- amends: [ADR-007](ADR-007-fila-redis.md)

## Contexto

A implantação de convênio em abril levou 5h30 nos 380 schemas. Parte das clínicas recebia erros enquanto o banco permanecia em versões diferentes.

## Opções consideradas

Paralelizar reduzia a janela sem eliminar o estado misto. Um banco por clínica multiplicava conexões. RLS exigia gerir contexto em conexões reutilizadas e conhecimento que faltava à equipe.

## Decisão

Migrar para tabelas compartilhadas em public com tenant_id e escopo Eloquent. A ata exige antes a proteção de campos. A identificação vem do usuário autenticado ou titular do token.

## Consequências positivas

A alteração de tabela passa a ocorrer uma única vez. Em 27 de junho Thiago confirmou as contagens após a migração.

## Consequências negativas

Consultas fora do escopo global exigem revisão e testes de isolamento. A separação física anterior desaparece.

A ata previa enviar tenant_id no job. Em `827b1b7`, `app/Jobs/EnviarLembreteAgendamento.php` passou a receber só agendamentoId. Needs Input — por que a implementação se afastou da ata? O comando de conversão de campos aparece em `1896d92`. A confirmação de contagens não comprova a conversão de cada campo. Needs Input — quando se verificou a conversão em todos os schemas?

## Divergência entre fontes

- **T (ata de 2022-05-20):** o motivo é o deploy, ou seja, o tempo de migração que cresce com o número de clínicas e o estado misto durante a publicação. A economia de RDS aparece como "efeito colateral bem-vindo", e Rafael pede para "não vender a mudança internamente como economia".
- **G (#geral, 2023-10-17):** Helena, preparando slides para o conselho, diz que "a unificação do banco foi pra economizar no RDS", e Thiago confirma que a conta caiu.
- **Fonte adotada:** T. É contemporânea à decisão, registra as opções avaliadas e liga a decisão ao incidente de 2022-04-12 (P). G é posterior, fala de memória para outro público e confirma só o efeito no custo, que T já previa. Por isso o motivo registrado aqui é o deploy, e a economia aparece como consequência.

## Evidências

T, opções e riscos, e P. G em 2023-10-17, 15h00–15h04. A em 2022-06-27. Tabelas em `08fab1a`, remoção em `827b1b7`.

- Implementação ou referência histórica em `396964c` · `app/Tenancy/TenantScope.php`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
- G · [contexto/slack/geral.md](../../contexto/slack/geral.md)
- P · [docs/postmortems/2022-04-12-deploy-travado.md](../../docs/postmortems/2022-04-12-deploy-travado.md)
- T · [contexto/atas/2022-05-20-reuniao-tenancy.md](../../contexto/atas/2022-05-20-reuniao-tenancy.md)
