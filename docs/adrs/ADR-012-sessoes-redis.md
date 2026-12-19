# ADR-012 · Compartilhar sessões do painel em Redis

- Status: Accepted
- Data: 2021-08-10
- relates to: [ADR-011](ADR-011-anexos-s3.md)

## Contexto

Usuários eram desconectados quando o balanceador alternava entre servidores. Os arquivos de sessão estavam no disco local.

## Opções consideradas

A contenção foi voltar a uma instância. Needs Input — faltam registros de comparação com outros drivers compartilhados.

## Decisão

Trocar o driver de sessão para Redis, aproveitando a conexão já disponível no ElastiCache.

## Consequências positivas

Em 18 de agosto, a equipe confirmou sessões em Redis e retomou as duas instâncias.

## Consequências negativas

A sessão passa a depender do serviço Redis. Needs Input — o canal não registra o comportamento acordado em caso de indisponibilidade.

## Evidências

A em 2021-08-10, 10h46–11h13 e 18/08, 08h50.

- Implementação ou referência histórica em `4e96d46` · `config/session.php`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
