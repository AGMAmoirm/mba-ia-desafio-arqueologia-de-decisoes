# ADR-014 · Unificar os dados com escopo por tenant_id

- Status: Accepted
- Data: 2022-05-20
- supersedes: [ADR-003](ADR-003-schema-por-clinica.md)
- depends on: [ADR-013](ADR-013-protecao-de-campos.md)
- amends: [ADR-010](ADR-010-tokens-sanctum.md)
- amends: [ADR-006](ADR-006-fila-redis.md)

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

## Evidências

T, opções e riscos, e P. G em 2023-10-17 atribui a mudança à economia de RDS. Adoto T por registrar a deliberação contemporânea, as opções e o incidente que a originou. A própria ata chama a economia de efeito colateral. A em 2022-06-27. Tabelas em `08fab1a`, remoção em `827b1b7`.

- Implementação ou referência histórica em `396964c` · `app/Tenancy/TenantScope.php`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
- G · [contexto/slack/geral.md](../../contexto/slack/geral.md)
- P · [docs/postmortems/2022-04-12-deploy-travado.md](../../docs/postmortems/2022-04-12-deploy-travado.md)
- T · [contexto/atas/2022-05-20-reuniao-tenancy.md](../../contexto/atas/2022-05-20-reuniao-tenancy.md)
