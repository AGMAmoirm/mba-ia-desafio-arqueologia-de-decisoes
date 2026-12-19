# ADR-010 · Autenticar o app com tokens Sanctum

- Status: Accepted
- Data: 2021-02-17
- depends on: [ADR-009](ADR-009-api-rest-versionada.md)
- amended by: [ADR-014](ADR-014-tenant-id.md)

## Contexto

Precisava ser possível revogar acesso diante de perda do dispositivo ou bloqueio do paciente.

## Opções consideradas

JWT stateless com lista de bloqueio ou refresh reintroduziria controle de estado segundo Rafael.

## Decisão

Usar tokens opacos do Sanctum por dispositivo, persistidos no banco. A associação da clínica mudou com a unificação.

## Consequências positivas

A remoção do registro permite revogar o token. A biblioteca faz parte do ecossistema Laravel.

## Consequências negativas

A persistência exigiu resolver como localizar a clínica no login. O fluxo original usou o schema da clínica. A implantação atual identifica o titular nas chamadas protegidas.

## Evidências

A em 2021-02-17, 10h20–10h30 e 18/02, 15h12–15h20. Emissão em `e75f608`, ajuste em `9356b12`.

- Implementação ou referência histórica em `e75f608` · `app/Http/Controllers/Api/V1/AuthController.php`.
- Configuração do Sanctum em `4381c6b` · `config/sanctum.php`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
