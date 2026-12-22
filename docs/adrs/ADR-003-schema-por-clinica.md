# ADR-003 · Separar clínicas por schema

- Status: Superseded
- Data: 2019-04-02
- depends on: [ADR-001](ADR-001-postgresql.md)
- superseded by: [ADR-015](ADR-015-tenant-id.md)

## Contexto

O advogado recomendou isolar dados de saúde para evitar que uma consulta sem filtro expusesse pacientes de outra clínica.

## Opções consideradas

Uma coluna clinica_id em tabelas compartilhadas dependeria do filtro em cada consulta.

## Decisão

Criar um schema por clínica e selecionar o search_path conforme o usuário. O arquivo citado é histórico, removido na unificação.

## Consequências positivas

As consultas ordinárias no schema selecionado não precisavam repetir o filtro de clínica.

## Consequências negativas

Provisionamento e migração passaram a se repetir por clínica. Em abril de 2022, 380 schemas levaram 5h30 para migrar.

## Evidências

K §3. D, seção Banco de dados e clínicas. P documenta o custo observado. Remoção em `827b1b7`.

- Implementação ou referência histórica em `7a4da6a` · `app/Http/Middleware/DefinirSchemaTenant.php`.
- D · [docs/ARQUITETURA.md](../../docs/ARQUITETURA.md)
- K · [contexto/atas/2019-04-02-kickoff-tecnico.md](../../contexto/atas/2019-04-02-kickoff-tecnico.md)
- P · [Postmortem do deploy](../postmortems/2022-04-12-deploy-travado.md)
