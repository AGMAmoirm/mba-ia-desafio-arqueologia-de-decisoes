# ADR-008 · Desacoplar o job do canal de entrega

- Status: Accepted
- Data: 2020-03-10
- amends: [ADR-007](ADR-007-fila-redis.md)
- amended by: [ADR-016](ADR-016-whatsapp-com-fallback.md)

## Contexto

O pedido imediato era SMS. Helena já antecipava WhatsApp como próximo canal.

## Opções consideradas

O job poderia chamar Twilio diretamente. A equipe escolheu uma interface com implementações intercambiáveis.

Em 10/03/2020, às 10h25, Juliana sugeriu que a clínica escolhesse o canal. Às 10h27, Rafael preferiu simplificar com uma configuração única no ambiente.

## Decisão

Fazer o job depender de CanalLembrete. Inicialmente uma configuração global selecionava uma implementação.

## Consequências positivas

A equipe relatou em 2023 que a entrada do WhatsApp praticamente não alterou o job.

## Consequências negativas

A configuração inicial de canal único não representava a cadeia de contingência. Foi necessário alterar a composição dos canais em 2023.

## Evidências

A em 2020-03-10, 10h22–10h30. G em 2023-09-12, 10h05–10h06. Mudança de composição em `16d93d2`.

- Implementação ou referência histórica em `850b301` · `app/Lembretes/CanalLembrete.php`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
- G · [contexto/slack/geral.md](../../contexto/slack/geral.md)
