# ADR-005 · Guardar anexos no disco da instância

- Status: Superseded
- Data: 2019-06-07
- superseded by: [ADR-011](ADR-011-anexos-s3.md)

## Contexto

O primeiro painel recebia documentos da recepção. A implantação descrita em julho usava uma VPS.

## Opções consideradas

Needs Input — faltam alternativas de armazenamento discutidas no MVP.

## Decisão

Persistir arquivos no disco local, por agendamento. A data é a introdução do upload. Needs Input — o documento descreve o mecanismo, mas omite o motivo da escolha.

## Consequências positivas

O download passava pela aplicação com conferência de login.

## Consequências negativas

Com duas instâncias o arquivo podia estar numa máquina e a requisição de leitura chegar à outra, causando 404 intermitente.

## Evidências

D, anexos e produção. A em 2021-08-10, 10h40–10h51.

- Implementação ou referência histórica em `33e9bfb` · `config/filesystems.php`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
- D · [docs/ARQUITETURA.md](../../docs/ARQUITETURA.md)
