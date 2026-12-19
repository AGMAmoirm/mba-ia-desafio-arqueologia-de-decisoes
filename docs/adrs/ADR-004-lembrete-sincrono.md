# ADR-004 · Enviar lembretes no comando agendado

- Status: Superseded
- Data: 2019-06-03
- superseded by: [ADR-006](ADR-006-fila-redis.md)

## Contexto

O MVP atendia três clínicas. Juliana relata que o ciclo inicial levava cerca de 20 segundos.

## Opções consideradas

Needs Input — a conversa de junho não preserva uma comparação entre arquiteturas de envio.

## Decisão

Executar a cada dez minutos o comando que seleciona consultas nas próximas 24 horas e envia e-mail por SMTP no próprio ciclo. O caminho é o da versão histórica.

## Consequências positivas

O processo atendeu ao volume inicial dentro do intervalo do cron.

## Consequências negativas

Com SMTP lento, um ciclo chegou a 14 minutos. Execuções sobrepostas selecionaram as mesmas consultas e pacientes receberam mensagens repetidas.

## Evidências

A em 2019-06-03, 15h40–15h42 e 2020-02-11, 09h14–09h22. D, seção de lembretes.

- Implementação ou referência histórica em `2187466` · `app/Console/Commands/EnviarLembretes.php`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
- D · [docs/ARQUITETURA.md](../../docs/ARQUITETURA.md)
