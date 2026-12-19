# ADR-016 · Priorizar WhatsApp com contingência por SMS

- Status: Accepted
- Data: 2023-09-12
- amends: [ADR-007](ADR-007-contrato-de-canais.md)
- amends: [ADR-008](ADR-008-sms-twilio.md)

## Contexto

No piloto de 40 clínicas, as faltas passaram de 18% para 11%. Rafael também citou custo e leitura do SMS.

## Opções consideradas

Manter só SMS preservaria o canal em uso. Dois intermediários BSP cobrariam adicional e armazenariam dados dos pacientes.

## Decisão

Preferir a Cloud API direta da Meta para pacientes com aceite. Na falta de aceite ou falha, seguir para SMS quando elegível. A cadeia implementa o contrato existente.

## Consequências positivas

O job pôde continuar recebendo um canal único. O piloto foi a evidência usada no anúncio, limitada às clínicas participantes.

## Consequências negativas

A integração direta precisa de template aprovado e registro de consentimento. O caminho de SMS continua necessário.

## Evidências

G em 2023-09-12, 10h00–10h32. Adaptador em `174d1ba`, aceite em `e1dc55f`, retirada do canal de e-mail em `5b4aca3`.

- Implementação ou referência histórica em `16d93d2` · `config/lembretes.php`.
- G · [contexto/slack/geral.md](../../contexto/slack/geral.md)
