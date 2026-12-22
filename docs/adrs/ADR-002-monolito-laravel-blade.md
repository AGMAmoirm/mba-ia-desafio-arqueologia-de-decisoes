# ADR-002 · Construir o painel no monólito Laravel com Blade

- Status: Accepted
- Data: 2019-04-02
- amended by: [ADR-010](ADR-010-api-rest-versionada.md)

## Contexto

A primeira mensalidade começaria em julho. Rafael e Juliana tinham três meses para entregar formulários e listagens a três clínicas.

## Opções consideradas

A equipe comparou a stack conhecida com Node e uma SPA React. Nenhum dos dois tinha experiência prática com essa combinação.

## Decisão

Manter um projeto PHP/Laravel, com telas renderizadas em Blade. A ata formaliza a direção que o commit da véspera já indicava.

## Consequências positivas

O MVP entrou no ar em 1º de julho. A equipe evitou aprender duas tecnologias e manter dois projetos no prazo.

## Consequências negativas

O painel renderizado não fornecia a interface necessária ao app. Em 2021 a equipe precisou acrescentar uma API.

## Evidências

K §1–2. A em 2019-07-01 e 2021-02-17, 10h02. O manifesto inicial está em `c5c258b`.

- Implementação ou referência histórica em `92b00f0` · `composer.json`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
- K · [contexto/atas/2019-04-02-kickoff-tecnico.md](../../contexto/atas/2019-04-02-kickoff-tecnico.md)
