# ADR-015 · Publicar mudanças de status como evento interno

- Status: Accepted
- Data: 2022-10-04
- relates to: [ADR-002](ADR-002-monolito-laravel-blade.md)

## Contexto

Os controllers da API e do painel passaram a usar o ponto de mudança de estado do modelo. A data marca o primeiro commit da decisão.

## Opções consideradas

Needs Input — não há registro de opções comparadas ou da discussão que originou o evento.

## Decisão

Salvar o novo estado e despachar AgendamentoStatusAlterado com o anterior quando o valor mudar. Needs Input — qual foi o motivo original? A lista de espera entrou depois.

## Consequências positivas

O mesmo evento alimenta o registro em log e, desde novembro de 2023, a atualização da lista de espera.

## Consequências negativas

Os dois efeitos dependem de a mudança passar pelo método que despacha o evento. Needs Input — quais custos a equipe discutiu?

## Evidências

Listener de log em `9c5c3ab`, lista em `3f24942`. Ligação atual em `app/Providers/EventServiceProvider.php`. Os canais exportados não documentam a motivação.

- Implementação ou referência histórica em `8aad4ed` · `app/Models/Agendamento.php`.
