# ADR-008 · Adotar SMS via Twilio para os lembretes

- Status: Accepted
- Data: 2020-03-10
- depends on: [ADR-007](ADR-007-contrato-de-canais.md)
- amended by: [ADR-016](ADR-016-whatsapp-com-fallback.md)

## Contexto

Seis clínicas relataram baixa leitura de e-mail. A Odonto Vila Mariana mediu 22% de faltas em fevereiro.

## Opções consideradas

Alterar texto e horários não resolvia a falta de leitura. A integração oficial do WhatsApp foi considerada burocrática naquele momento.

## Decisão

Adotar SMS com Twilio, pela simplicidade da API e oferta de número brasileiro. A implantação começou nas três parceiras.

## Consequências positivas

A equipe conseguiu iniciar a implantação em 16 de março. Em 2023 o canal continuou atendendo pacientes sem aceite de WhatsApp.

## Consequências negativas

Rafael relatou custo por mensagem e menor leitura que no WhatsApp. A política de 2023 mudou a prioridade do SMS.

## Evidências

A em 2020-03-10, 10h02–10h24 e 16/03, 11h45. G em 2023-09-12, 10h01 e 10h18.

- Implementação ou referência histórica em `8aad430` · `app/Lembretes/Canais/SmsTwilio.php`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
- G · [contexto/slack/geral.md](../../contexto/slack/geral.md)
