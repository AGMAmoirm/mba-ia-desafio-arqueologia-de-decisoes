# Decisões da Horalis

Leia a sequência pelas datas de decisão. Quando só há implementação, a data indica a primeira evidência localizada e a ADR diz isso. Accepted identifica uma escolha vigente, inclusive quando emendada. Superseded indica substituição integral. A marca Needs Input delimita lacunas nas fontes.

## Linha do tempo

| Nº | Data | Título | Status |
|---|---|---|---|
| 001 | 2019-04-01 | [ADR-001 · Persistir os dados em PostgreSQL](ADR-001-postgresql.md) | Accepted |
| 002 | 2019-04-02 | [ADR-002 · Construir o painel no monólito Laravel com Blade](ADR-002-monolito-laravel-blade.md) | Accepted |
| 003 | 2019-04-02 | [ADR-003 · Separar clínicas por schema](ADR-003-schema-por-clinica.md) | Superseded |
| 004 | 2019-04-02 | [ADR-004 · Hospedar a produção numa única VPS](ADR-004-hospedagem-vps.md) | Superseded |
| 005 | 2019-06-03 | [ADR-005 · Enviar lembretes no comando agendado](ADR-005-lembrete-sincrono.md) | Superseded |
| 006 | 2019-06-07 | [ADR-006 · Guardar anexos no disco da instância](ADR-006-anexos-locais.md) | Superseded |
| 007 | 2020-02-12 | [ADR-007 · Transferir o envio para uma fila Redis](ADR-007-fila-redis.md) | Accepted |
| 008 | 2020-03-10 | [ADR-008 · Desacoplar o job do canal de entrega](ADR-008-contrato-de-canais.md) | Accepted |
| 009 | 2020-03-10 | [ADR-009 · Adotar SMS via Twilio para os lembretes](ADR-009-sms-twilio.md) | Accepted |
| 010 | 2021-02-17 | [ADR-010 · Versionar a API REST do paciente pela URL](ADR-010-api-rest-versionada.md) | Accepted |
| 011 | 2021-02-17 | [ADR-011 · Autenticar o app com tokens Sanctum](ADR-011-tokens-sanctum.md) | Accepted |
| 012 | 2021-05-11 | [ADR-012 · Migrar a produção da VPS para serviços gerenciados da AWS](ADR-012-migracao-para-aws.md) | Accepted |
| 013 | 2021-08-10 | [ADR-013 · Compartilhar anexos em S3 com URL temporária](ADR-013-anexos-s3.md) | Accepted |
| 014 | 2022-05-04 | [ADR-014 · Cifrar CPF e notas preservando a busca por CPF](ADR-014-protecao-de-campos.md) | Accepted |
| 015 | 2022-05-20 | [ADR-015 · Unificar os dados com escopo por tenant_id](ADR-015-tenant-id.md) | Accepted |
| 016 | 2023-09-12 | [ADR-016 · Priorizar WhatsApp com contingência por SMS](ADR-016-whatsapp-com-fallback.md) | Accepted |

## Relações

A seta parte da decisão que substitui, emenda, depende da outra ou se relaciona com ela. Cada seta corresponde a um metadado de relação na ADR de origem. Nos pares de substituição e emenda, a ADR de destino traz o inverso (`superseded by`, `amended by`).

```mermaid
flowchart LR
    D3["ADR-003"] -->|depends on| D1["ADR-001"]
    D7["ADR-007"] -->|supersedes| D5["ADR-005"]
    D8["ADR-008"] -->|amends| D7["ADR-007"]
    D9["ADR-009"] -->|depends on| D8["ADR-008"]
    D10["ADR-010"] -->|amends| D2["ADR-002"]
    D11["ADR-011"] -->|depends on| D10["ADR-010"]
    D12["ADR-012"] -->|supersedes| D4["ADR-004"]
    D12["ADR-012"] -->|relates to| D7["ADR-007"]
    D13["ADR-013"] -->|supersedes| D6["ADR-006"]
    D13["ADR-013"] -->|depends on| D12["ADR-012"]
    D15["ADR-015"] -->|supersedes| D3["ADR-003"]
    D15["ADR-015"] -->|depends on| D14["ADR-014"]
    D15["ADR-015"] -->|amends| D11["ADR-011"]
    D15["ADR-015"] -->|amends| D7["ADR-007"]
    D16["ADR-016"] -->|amends| D8["ADR-008"]
    D16["ADR-016"] -->|amends| D9["ADR-009"]
```

## Candidatos avaliados que não viraram ADR

Critério: a regra dos 3 Es. A decisão precisa ser **estrutural** (muda componentes, fronteiras, dados ou dependências externas), **evidente** (comprovada em commit ou rastro) e **estável** (vigorou, não foi teste nem ajuste transitório). Falhar em um dos três basta para ficar de fora.

| Candidato e evidência | Estrutural? | Evidente? | Estável? | Conclusão |
|---|---|---|---|---|
| Busca com Scout e Meilisearch: `a08461f`, `0494bd3`, `8629f57`, revertidos em `a9de541`, `307e564` e `c99efbb`; G de 2023-05-09 a 2023-06-07 | Seria (serviço novo no compose) | Sim | **Não**: prova de conceito de três semanas, revertida | O status Rejected registra uma proposta de decisão recusada. Aqui não houve proposta de adoção. Rafael autorizou um teste com prazo ("ok, mas é teste. duas semanas e a gente decide"), e o resultado foi manter a busca no banco, que já existia. Não sobra decisão nova a registrar. Uma ADR Rejected daria ao experimento o peso de uma escolha arquitetural que a equipe não chegou a fazer. |
| Troca do php-cs-fixer pelo Pint: `d179407`, `97ab0bf`; G 2023-01-10 | **Não**: ferramenta de formatação | Sim | Sim | Afeta o fluxo de trabalho, não a arquitetura do produto. O tamanho do diff não torna a escolha estrutural. |
| Correção do fuso dos lembretes: `81c9949`; G 2022-11-08 | **Não**: reparo dentro do comando existente | Sim | Sim | Corrige um defeito introduzido na unificação e preserva a regra existente. Não há escolha nova. |
| Timeout, tentativas e backoff dos jobs: `83763e2`; A 2024-03-12 | **Não**: parâmetros da fila da [ADR-007](ADR-007-fila-redis.md) | Sim | Não necessariamente: valores mudam conforme o provedor | Ajuste operacional, sem nova fronteira. |
| Extração do serviço de Disponibilidade: `e3b2252`, `8cd4f7d` | **Não**: refatoração interna | Sim | Sim | Sem rastro de alternativas nem de mudança sistêmica. |
| Upgrades de versão: PostgreSQL 13/15/16 (`ea99585`, `3962b4f`, `c83bd4a`), Laravel e PHP (`5f57d55`, `2069974`, `9cae2ef`, `40d1dc9`) | **Não**: mesmo produto, versão nova | Sim | **Não**: o número de versão é transitório | Não alteram o modelo de persistência nem a arquitetura. As decisões de produto estão nas [ADR-001](ADR-001-postgresql.md) e [ADR-002](ADR-002-monolito-laravel-blade.md). |
| Sentry para erros: `2bc64ae` (2019-09-10), `config/sentry.php`, atualizado em `4e03756` | **Não**: ferramenta operacional plugada no handler de exceções | Sim | Sim | Não muda componentes, dados nem fluxo da aplicação. Nenhum rastro registra motivo ou alternativa. Aparece no HLD (observabilidade) e no C4 como sistema externo, sem ADR. |
| Remoção do canal de e-mail dos lembretes: `5b4aca3` (2023-12-05); MailHog fora do compose em `9ca4b39` | **Não** por si: a interface da [ADR-008](ADR-008-contrato-de-canais.md) continua; sai uma implementação sem uso | Sim | Sim | É a limpeza que segue a [ADR-016](ADR-016-whatsapp-com-fallback.md), que já cita esse commit. As fontes não registram deliberação própria. |
| Evento interno de mudança de status: `8aad4ed`, `9c5c3ab`; listener da lista de espera em `3f24942` | **Não**: padrão de evento e listeners do Laravel dentro do mesmo processo, sem container, fronteira ou dependência nova | Sim | Sim | Mesma classe da extração de Disponibilidade: organização interna do código. Nenhum rastro registra motivo ou alternativa. O mecanismo está descrito no HLD. Na versão anterior deste pacote era a ADR-015; saiu para abrir espaço às ADRs de hospedagem dentro do limite de 16. |
| Sessões do painel no Redis: `4e96d46`; A 2021-08-10, 11h06–11h13 | **Não** isoladamente: troca de driver sobre o Redis já adotado ([ADR-007](ADR-007-fila-redis.md)) e já gerenciado no ElastiCache ([ADR-012](ADR-012-migracao-para-aws.md)) | Sim | Sim | Nas palavras de Rafael, "sessão é só SESSION_DRIVER=redis, usa a conexão que já existe". A escolha estrutural, tirar o estado local das instâncias atrás do balanceador, está registrada nas ADR-012 e [ADR-013](ADR-013-anexos-s3.md), que cita a troca. Na versão anterior era a ADR-012. |

## Nota de revisão (2026-12-21)

A primeira versão deste pacote não registrava a hospedagem: a VPS de 2019, depois substituída pela AWS em 2021. As duas decisões entraram como ADR-004 e ADR-012, e as demais foram renumeradas em ordem cronológica. Para respeitar o limite de 16 ADRs do enunciado, saíram duas ADRs. A antiga ADR-012 (sessões em Redis) foi a troca de driver de menor peso estrutural, e a antiga ADR-015 (evento interno de status) era um padrão de código sem rastro de deliberação. As duas foram para a tabela acima com a justificativa pelos 3 Es. Correspondência entre a numeração antiga e a atual: 004→005, 005→006, 006→007, 007→008, 008→009, 009→010, 010→011, 011→013, 013→014 e 014→015. As ADR-001, 002, 003 e 016 mantiveram o número.
