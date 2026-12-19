# Horalis · Arquitetura atual

Referência de código `683762f`. Este retrato descreve o que o repositório implementa. O [Compose](../docker-compose.yml) especifica a topologia de desenvolvimento. A quantidade de réplicas em produção hoje permanece desconhecida.

## Objetivo técnico

Uma mesma aplicação agenda consultas para clínicas distintas. A recepção e os profissionais usam o painel. O paciente consulta horários e mantém suas reservas pelo app externo. O sistema também guarda anexos, processa mudanças de status e dispara lembretes. O app é um cliente do contrato HTTP e está fora do repositório.

## Arquitetura geral

O [monólito Laravel e Blade](adrs/ADR-002-monolito-laravel-blade.md) expõe o painel web e uma [API REST versionada](adrs/ADR-009-api-rest-versionada.md). Nginx entrega arquivos públicos e encaminha PHP para o processo FPM. O worker e o scheduler rodam a mesma imagem de aplicação com comandos diferentes. O conjunto roda com PHP 8.2 e Laravel 10. [Dockerfile](../docker/Dockerfile) · [Dependências](../composer.json)

| Serviço no Compose | Responsabilidade e comunicação |
|---|---|
| nginx | HTTP na porta 8080 do host, arquivos estáticos e FastCGI para app. |
| app | Controllers, autenticação, agenda, modelos e views. O entrypoint espera o banco, executa migrations e seed e grava o marcador antes de iniciar o PHP-FPM. O arquivo indica o fim da preparação, sem comprovar que o processo já atende. |
| postgres | [PostgreSQL 16](adrs/ADR-001-postgresql.md) com volume persistente, tabelas compartilhadas e registros de acesso. |
| redis | Redis 7 para [sessões](adrs/ADR-012-sessoes-redis.md), cache, travas e [fila de lembretes](adrs/ADR-006-fila-redis.md). |
| scheduler | `schedule:work` executa a seleção periódica de agendamentos no banco e despacha jobs no Redis. |
| worker | `queue:work redis` consome notificacoes e default, carrega agendamentos no PostgreSQL e usa os canais configurados. |
| s3 | Adobe S3Mock local na porta 9090, com bucket horalis-anexos. Implementa a interface de [armazenamento de anexos](adrs/ADR-011-anexos-s3.md). |

[Contexto C1](c4/horalis-c1.puml) · [Containers C2](c4/horalis-c2.puml) · [Componentes de app C3](c4/horalis-c3.puml)

## Componentes e fluxo de requisição

1. [Rotas web](../routes/web.php) separam login, logout, saúde e painel protegido. [Rotas v1](../routes/api.php) separam emissão do token e recursos autenticados. O [middleware](../app/Http/Middleware/IdentificarTenant.php) resolve a clínica pelo principal autenticado e preenche TenantContext.
2. O [serviço de disponibilidade](../app/Agenda/Disponibilidade.php) considera janelas do profissional, duração do serviço, bloqueios e conflito com reservas. O [painel](../app/Http/Controllers/AgendamentoController.php) confere bloqueio e conflito antes de gravar. A [API](../app/Http/Controllers/Api/V1/AgendamentoController.php) usa transação e lockForUpdate no profissional ativo. Confere conflito e horários disponíveis e cria o novo agendamento. No reagendamento, cancela o anterior do mesmo paciente na transação.
3. [Agendamento.alterarStatus](../app/Models/Agendamento.php) ignora transição para o mesmo valor. Quando altera e salva, despacha o [evento interno](adrs/ADR-015-evento-de-status.md). O [provedor de eventos](../app/Providers/EventServiceProvider.php) aciona registro em log e [listener da lista de espera](../app/Listeners/AvisarListaEspera.php). No cancelamento, o listener filtra clínica, data, profissional compatível e ausência de aviso, grava avisado_em e escreve no log. Esse caminho não comprova entrega de mensagem externa.
4. [AnexoController](../app/Http/Controllers/AnexoController.php) valida tipo e tamanho, delega upload e redireciona o download. [ArmazenamentoAnexos](../app/Anexos/ArmazenamentoAnexos.php) gera caminho por clínica, agendamento e UUID. O navegador usa a URL assinada, válida por dez minutos.

## Modelo de dados

A clínica é o tenant. Cada usuário da equipe pertence a uma clínica. Os modelos clínicos usam [tenant_id e escopo global](adrs/ADR-014-tenant-id.md). Profissionais têm faixas semanais de disponibilidade e bloqueios. O agendamento liga paciente, profissional e serviço e armazena início, fim, status, convênio, link de teleconsulta, notas clínicas e instante de envio do lembrete. Os metadados do anexo ficam no banco e os bytes ficam no armazenamento de objetos. A lista de espera registra a data desejada e pode limitar a busca a um profissional.

O cadastro de [Paciente](../app/Models/Paciente.php) guarda o aceite de WhatsApp e recalcula cpf_hash quando o CPF muda. [PacienteController](../app/Http/Controllers/PacienteController.php) pesquisa nome com ILIKE no banco e CPF por igualdade do índice calculado. A tabela de tokens do Sanctum associa os dispositivos aos titulares.

## Interfaces públicas

| Consumidor | Operação | Comportamento |
|---|---|---|
| Equipe | GET /, GET e POST /login, POST /logout, GET /agenda, GET /agendamentos/novo | Sessão web e telas Blade. |
| Equipe | POST /agendamentos, PATCH /agendamentos/{id}/status | Marcar e alterar o estado da consulta. |
| Equipe | POST /agendamentos/{id}/anexos, GET /anexos/{id} | Upload e redirecionamento temporário. |
| Equipe | GET e POST /pacientes, GET /pacientes/busca, GET /pacientes/{id}, GET /profissionais e GET /lista-espera | Cadastros, busca e atendimento. |
| App | POST /api/v1/auth/token | Clínica por slug, email, senha e dispositivo opcional. Retorna Bearer com 201 ou credenciais inválidas com 422. |
| App autenticado | GET /api/v1/horarios e GET /api/v1/agendamentos | Horários e lista do paciente com páginas de 20 registros. |
| App autenticado | POST /api/v1/agendamentos | Criação ou reagendamento com reagendar_de. Retorna 201, conflito 409 ou horário inválido 422. |
| App autenticado | DELETE /api/v1/agendamentos/{id} | Cancela uma consulta do próprio paciente e retorna 204. |
| Operação | GET /health | Responde com status ok. |

## Processamento assíncrono

O [scheduler](../app/Console/Kernel.php) executa `lembretes:enfileirar` a cada dez minutos com withoutOverlapping. O [comando](../app/Console/Commands/EnfileirarLembretes.php) calcula as próximas 24 horas no fuso de cada clínica, seleciona agendados ou confirmados ainda sem envio e usa Cache::add por ID, com validade de uma hora. O [job](../app/Jobs/EnviarLembreteAgendamento.php) recebe somente o identificador do agendamento e verifica novamente existência, atividade e envio prévio. Após o sucesso marca lembrete_enviado_em.

A [fábrica](../app/Lembretes/FabricaDeCanais.php) monta a [interface de canais](adrs/ADR-007-contrato-de-canais.md) na ordem de [configuração](../config/lembretes.php). [WhatsApp Cloud](adrs/ADR-016-whatsapp-com-fallback.md) exige telefone e aceite. A [cadeia](../app/Lembretes/CanalComFallback.php) pula implementações inelegíveis e, em falha, tenta [SMS Twilio](adrs/ADR-008-sms-twilio.md) se houver telefone. Esgotados os canais, lança exceção. O exemplo de ambiente usa drivers de log nos dois canais. As integrações reais dependem de configuração externa.

## Escalabilidade

A sessão compartilhada e o bucket permitem alternar instâncias web. O consumidor da fila pode ser operado separadamente da API. O job declara três tentativas, timeout de 30 s e backoff configurado em 30/120/300 s. O worker usa timeout de 60 s e o [Redis na configuração da fila](../config/queue.php) usa retry_after de 90 s. O vetor de backoff não aumenta o limite de tentativas. Uma mudança de estrutura das tabelas compartilhadas é aplicada uma vez para todas as clínicas.

## Segurança

A [emissão de tokens](../app/Http/Controllers/Api/V1/AuthController.php) identifica a clínica antes de validar o paciente. Nas chamadas seguintes, [Sanctum](adrs/ADR-010-tokens-sanctum.md) identifica o titular. A aplicação usa [proteção em nível de campo](adrs/ADR-013-protecao-de-campos.md) para CPF e notas e um [HMAC do CPF normalizado](../app/Criptografia/HashCpf.php) com chave de configuração própria para a busca. O [escopo Eloquent](../app/Tenancy/TenantScope.php) acrescenta o filtro quando há contexto ativo. A [trait de tenant](../app/Tenancy/BelongsToTenant.php) atua na criação dos registros.

## Observabilidade

O ambiente de exemplo direciona logs a stderr. Falhas de canal geram avisos, mudanças de estado e avisos de lista de espera geram registros e o comando informa a quantidade enfileirada. O [handler de exceções](../app/Exceptions/Handler.php) integra Sentry, cujo recebimento depende da configuração. A rota de saúde responde com valor fixo. Os testes de prontidão do Compose são distintos dessa rota.

## Riscos observáveis

- **Isolamento fora da requisição.** A [ata de 2022](../contexto/atas/2022-05-20-reuniao-tenancy.md) previa tenant_id no payload do job. O código leva somente agendamentoId. A seleção inicial filtra a clínica, mas o carregamento no worker depende do ID e o escopo só atua com contexto ativo.
- **Concorrência de agenda.** O painel consulta conflitos antes da escrita sem o mesmo bloqueio explícito da API. Duas operações próximas podem observar a mesma disponibilidade.
- **Reentrega.** Se o provedor aceitar a mensagem e o processo cair antes da gravação do marcador, uma nova execução pode repetir a chamada.
- **Visibilidade operacional.** Um HTTP 200 em /health não demonstra consumo da fila, disponibilidade do armazenamento ou funcionamento dos canais. O log da lista de espera tampouco confirma recebimento pelo paciente.
