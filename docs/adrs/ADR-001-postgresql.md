# ADR-001 · Persistir os dados em PostgreSQL

- Status: Accepted
- Data: 2019-04-01


## Contexto

O ambiente inicial já declara o serviço postgres. A ata do dia seguinte diz que Rafael já o configurara.

## Opções consideradas

Needs Input — quais outros bancos chegaram a ser avaliados?

## Decisão

Usar PostgreSQL como banco relacional da aplicação. A data corresponde ao primeiro registro técnico. Needs Input — por que a equipe escolheu esse produto?

## Consequências positivas

A equipe utilizou os schemas do mesmo banco para separar clínicas ainda no MVP.

## Consequências negativas

Needs Input — qual custo foi atribuído à escolha do banco em si? O incidente de 2022 diz respeito à estratégia de schemas.

## Evidências

K §2 e §3. O histórico sustenta a configuração anterior à reunião.

- Implementação ou referência histórica em `c5c258b` · `docker-compose.yml`.
- K · [contexto/atas/2019-04-02-kickoff-tecnico.md](../../contexto/atas/2019-04-02-kickoff-tecnico.md)
