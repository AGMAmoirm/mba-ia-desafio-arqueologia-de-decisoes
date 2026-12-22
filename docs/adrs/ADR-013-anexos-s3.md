# ADR-013 · Compartilhar anexos em S3 com URL temporária

- Status: Accepted
- Data: 2021-08-10
- supersedes: [ADR-006](ADR-006-anexos-locais.md)
- depends on: [ADR-012](ADR-012-migracao-para-aws.md)

## Contexto

Na AWS ([ADR-012](ADR-012-migracao-para-aws.md)), a segunda instância da aplicação subiu atrás do balanceador em 2021-08-09 e introduziu erros intermitentes após upload: o arquivo ficava no disco de uma instância e o download caía na outra. A equipe retirou a instância durante a investigação. No mesmo movimento, Rafael mandou as sessões, também gravadas em disco local, para o Redis do ElastiCache ("sessão é só SESSION_DRIVER=redis", A 2021-08-10, 11h13; implementação em `4e96d46`). Essa troca de driver não tem ADR própria; o índice explica por quê.

## Opções consideradas

Voltar a uma instância com disco local conteve o incidente. Needs Input — quais outros serviços compartilhados foram comparados?

## Decisão

Usar bucket privado e entregar o download por URL pré-assinada de curta duração.

## Consequências positivas

A equipe validou leituras alternando instâncias em 18 de agosto.

## Consequências negativas

A transição exigiu copiar cerca de 41 mil objetos, conferir contagens e só então apagar as cópias locais.

## Evidências

A em 2021-08-10, 10h40–11h12 e 12–19/08. Configuração em `72295a3`, cópia em `220dd2e`.

- Implementação ou referência histórica em `1eec607` · `app/Anexos/ArmazenamentoAnexos.php`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
