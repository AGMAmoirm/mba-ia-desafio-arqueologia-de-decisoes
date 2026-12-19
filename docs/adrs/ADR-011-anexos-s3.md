# ADR-011 · Compartilhar anexos em S3 com URL temporária

- Status: Accepted
- Data: 2021-08-10
- supersedes: [ADR-005](ADR-005-anexos-locais.md)

## Contexto

A segunda instância introduziu erros intermitentes após upload. A equipe retirou a instância durante a investigação.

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
