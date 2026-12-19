# ADR-009 · Versionar a API REST do paciente pela URL

- Status: Accepted
- Data: 2021-02-17
- amends: [ADR-002](ADR-002-monolito-laravel-blade.md)

## Contexto

O app introduziu clientes instalados que poderiam ficar meses sem atualização. O contrato precisava sobreviver a versões diferentes do cliente.

## Opções consideradas

Versão em header foi discutida. Beatriz preferiu visibilidade em log, roteamento direto e configuração da URL base.

O [plano de 2019](../ARQUITETURA.md) mencionava GraphQL. A conversa de 17/02/2021 justifica onde colocar a versão. Needs Input — por que REST prevaleceu sobre a previsão de GraphQL?

## Decisão

Expor REST em /api/v1 no monólito. A proposta de v2 era condicional a mudança incompatível.

## Consequências positivas

A versão 3.0 do app ainda usava a v1 em agosto de 2023.

## Consequências negativas

O time assumiu a manutenção da versão anterior durante eventual transição incompatível.

## Evidências

A em 2021-02-17, 10h00–10h16 e 10h30, e 2023-08-01. Horários em `c1f87bc`, agendamentos em `5d1b376`.

- Implementação ou referência histórica em `e75f608` · `routes/api.php`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
