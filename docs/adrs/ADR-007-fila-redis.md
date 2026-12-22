# ADR-007 · Transferir o envio para uma fila Redis

- Status: Accepted
- Data: 2020-02-12
- supersedes: [ADR-005](ADR-005-lembrete-sincrono.md)
- amended by: [ADR-008](ADR-008-contrato-de-canais.md)
- amended by: [ADR-015](ADR-015-tenant-id.md)

## Contexto

A execução síncrona passou a ultrapassar o intervalo do cron. Somente pular ciclos evitaria sobreposição ao custo de atrasar os lembretes.

## Opções consideradas

O driver database imporia polling e locks ao PostgreSQL já pressionado. SQS exigiria abrir uma conta AWS que a equipe ainda não tinha.

## Decisão

Separar seleção e entrega. O comando agenda um job por lembrete na fila notificacoes, com worker dedicado e proteção contra despacho repetido.

## Consequências positivas

Em 17 de fevereiro o comando passou a levar três segundos. No dia seguinte Marcos relatou ausência de novas reclamações de duplicidade.

## Consequências negativas

O worker e a fila exigem operação coordenada. Em 2024, timeouts desalinhados contribuíram para reexecução após envio.

Com a unificação, o job deixou de receber o identificador da clínica e passou a receber apenas o do agendamento (`827b1b7`).

## Evidências

A em 2020-02-11 e 2020-02-12, 10h10–10h29, 17–18/02 e 2024-03-12. Job em `2fb26b9`, comando em `d79772d`, trava em `8142e75` e ajuste em `83763e2`.

- Implementação ou referência histórica em `e4cf1d5` · `docker-compose.yml`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
