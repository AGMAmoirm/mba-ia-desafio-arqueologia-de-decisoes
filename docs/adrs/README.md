# Decisões da Horalis

Leia a sequência pelas datas de decisão. Quando só há implementação, a data indica a primeira evidência localizada. Accepted identifica uma escolha vigente, inclusive quando emendada. Superseded indica substituição integral. A marca Needs Input delimita lacunas nas fontes.

| Data | Decisão | Status |
|---|---|---|
| 2019-04-01 | [ADR-001 · Persistir os dados em PostgreSQL](ADR-001-postgresql.md) | Accepted |
| 2019-04-02 | [ADR-002 · Construir o painel no monólito Laravel com Blade](ADR-002-monolito-laravel-blade.md) | Accepted |
| 2019-04-02 | [ADR-003 · Separar clínicas por schema](ADR-003-schema-por-clinica.md) | Superseded |
| 2019-06-03 | [ADR-004 · Enviar lembretes no comando agendado](ADR-004-lembrete-sincrono.md) | Superseded |
| 2019-06-07 | [ADR-005 · Guardar anexos no disco da instância](ADR-005-anexos-locais.md) | Superseded |
| 2020-02-12 | [ADR-006 · Transferir o envio para uma fila Redis](ADR-006-fila-redis.md) | Accepted |
| 2020-03-10 | [ADR-007 · Desacoplar o job do canal de entrega](ADR-007-contrato-de-canais.md) | Accepted |
| 2020-03-10 | [ADR-008 · Adotar SMS via Twilio para os lembretes](ADR-008-sms-twilio.md) | Accepted |
| 2021-02-17 | [ADR-009 · Versionar a API REST do paciente pela URL](ADR-009-api-rest-versionada.md) | Accepted |
| 2021-02-17 | [ADR-010 · Autenticar o app com tokens Sanctum](ADR-010-tokens-sanctum.md) | Accepted |
| 2021-08-10 | [ADR-011 · Compartilhar anexos em S3 com URL temporária](ADR-011-anexos-s3.md) | Accepted |
| 2021-08-10 | [ADR-012 · Compartilhar sessões do painel em Redis](ADR-012-sessoes-redis.md) | Accepted |
| 2022-05-04 | [ADR-013 · Cifrar CPF e notas preservando a busca por CPF](ADR-013-protecao-de-campos.md) | Accepted |
| 2022-05-20 | [ADR-014 · Unificar os dados com escopo por tenant_id](ADR-014-tenant-id.md) | Accepted |
| 2022-10-04 | [ADR-015 · Publicar mudanças de status como evento interno](ADR-015-evento-de-status.md) | Accepted |
| 2023-09-12 | [ADR-016 · Priorizar WhatsApp com contingência por SMS](ADR-016-whatsapp-com-fallback.md) | Accepted |

## Relações

A seta parte da decisão que substitui, emenda, depende da outra ou se relaciona com ela. Os números correspondem ao índice.

```mermaid
flowchart LR
    D3["ADR-003"] -->|depends on| D1["ADR-001"]
    D6["ADR-006"] -->|supersedes| D4["ADR-004"]
    D7["ADR-007"] -->|amends| D6["ADR-006"]
    D8["ADR-008"] -->|depends on| D7["ADR-007"]
    D9["ADR-009"] -->|amends| D2["ADR-002"]
    D10["ADR-010"] -->|depends on| D9["ADR-009"]
    D11["ADR-011"] -->|supersedes| D5["ADR-005"]
    D12["ADR-012"] -->|relates to| D11["ADR-011"]
    D14["ADR-014"] -->|supersedes| D3["ADR-003"]
    D14["ADR-014"] -->|depends on| D13["ADR-013"]
    D14["ADR-014"] -->|amends| D10["ADR-010"]
    D14["ADR-014"] -->|amends| D6["ADR-006"]
    D15["ADR-015"] -->|relates to| D2["ADR-002"]
    D16["ADR-016"] -->|amends| D7["ADR-007"]
    D16["ADR-016"] -->|amends| D8["ADR-008"]
```

## Candidatos descartados pela regra dos 3 Es

| Candidato e evidência | Estrutural, evidente e estável? |
|---|---|
| Busca Scout/Meilisearch, `a08461f`, `8629f57`, `a9de541`, `307e564`, `c99efbb` | O experimento alterou a estrutura e tem evidência. Faltou estabilidade. Em 09/05/2023 Rafael autorizou um teste com prazo. Em 06/06 o time registrou ganho pequeno e custo de reindexação e reverteu a prova de conceito. |
| Troca de formatador, `d179407` e `97ab0bf` | Evidente e duradoura no fluxo de trabalho. O tamanho do diff não torna a escolha estrutural para a arquitetura do produto. |
| Correção do fuso de lembretes, `81c9949` | O incidente de 08/11/2022 comprova o erro e a correção preserva uma regra estável. Foi um reparo de comportamento dentro do comando existente. |
| Timeout e tentativas, `83763e2` | O incidente e os parâmetros são evidentes. Os valores são ajustes operacionais da fila existente e podem mudar conforme o provedor. Não estabelecem nova fronteira estrutural. |
| Extração de Disponibilidade, `e3b2252` e `8cd4f7d` | O compartilhamento do serviço é evidente. O histórico mostra refatoração interna, sem evidência de uma nova decisão sistêmica ou de alternativas discutidas. |
| Atualizar PostgreSQL para 16, `c83bd4a` | A versão é observável e o banco permanece o mesmo. O número de versão é transitório e a atualização isolada não altera o modelo de persistência. |
