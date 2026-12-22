# ADR-014 · Cifrar CPF e notas preservando a busca por CPF

- Status: Accepted
- Data: 2022-05-04


## Contexto

A DPO condicionou a unificação à proteção de campos sensíveis e à conversão prévia do acervo.

## Opções consideradas

A proteção de disco isolada não cobria leitura direta das colunas. Adiar a conversão para depois da migração contrariava a orientação recebida.

## Decisão

Adotar casts encrypted em CPF e notas clínicas e armazenar uma impressão com chave para localizar CPF normalizado. Rafael confirmou a medida em 4 de maio.

## Consequências positivas

A recepção conserva a busca por igualdade sem consultar o CPF em claro na tabela.

## Consequências negativas

A equipe precisou converter registros legados e confirmar a cobertura em todos os schemas antes da unificação.

## Evidências

E, itens 1–4 e resposta de 04/05. T, condição para unificação. Busca em `98ff77d`, `app/Criptografia/HashCpf.php` e notas em `app/Models/Agendamento.php`.

- Implementação ou referência histórica em `1be1d22` · `app/Models/Paciente.php`.
- T · [contexto/atas/2022-05-20-reuniao-tenancy.md](../../contexto/atas/2022-05-20-reuniao-tenancy.md)
- E · [contexto/emails/2022-05-03-dpo-criptografia.md](../../contexto/emails/2022-05-03-dpo-criptografia.md)
