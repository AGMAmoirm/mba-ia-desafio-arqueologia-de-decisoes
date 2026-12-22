# ADR-004 · Hospedar a produção numa única VPS

- Status: Superseded
- Data: 2019-04-02
- superseded by: [ADR-012](ADR-012-migracao-para-aws.md)

## Contexto

O MVP tinha três meses de prazo para três clínicas parceiras. Na divisão de responsabilidades do kickoff, Rafael ficou com estrutura do projeto, servidor e banco.

## Opções consideradas

Needs Input — a ata registra a hospedagem apenas como "outro ponto de stack", sem alternativas comparadas, como nuvem gerenciada ou PaaS, e sem critério de escolha.

## Decisão

Rodar a produção numa VPS contratada por Rafael, que cuidaria do servidor e dos backups. O documento de arquitetura de 2019 detalha o arranjo: nginx, PHP-FPM, PostgreSQL e cron no mesmo servidor, com backup diário do banco feito pelo provedor. O deploy era por SSH, com `scripts/deploy.sh`. A partir de 2020 o worker da fila também rodou na VPS, sob supervisor. Needs Input — por que uma VPS própria, e não outra forma de hospedagem?

## Consequências positivas

O arranjo sustentou o MVP, que entrou no ar em 2019-07-01. Em 2020 também comportou a fila Redis e o worker em contêineres na mesma máquina, sem abrir conta em outro provedor só para ter fila.

## Consequências negativas

- Banco, envio de e-mail e aplicação disputavam a mesma máquina. O SMTP da VPS ficava lento à tarde e foi um dos fatores do lembrete que levou 14 minutos. O PostgreSQL "já fica apertado na VPS de tarde", argumento usado contra o driver de fila em banco.
- SQS foi descartado em 2020 porque a equipe "nem tá na aws".
- Disco e backups dependiam de uma pessoa. Em maio de 2020 o disco chegou a 85% por causa de dumps antigos.
- O script de deploy colocava a aplicação em manutenção (`php artisan down`) durante cada publicação.

## Evidências

K §2 ("Hospedagem: uma VPS contratada pelo Rafael") e §4. D, seção Infraestrutura, mantida na atualização `dd800dc`. A em 2019-07-01, 09h00; 2020-02-11, 09h22; 2020-02-12, 10h15–10h21; 2020-05-06, 14h20–14h24, e 2021-06-07, 09h35 (anúncio do desligamento da VPS). Worker sob supervisor em `e4cf1d5` (`scripts/supervisor/horalis-worker.conf`). Script e crontab removidos em `cad4e26`.

- Implementação ou referência histórica em `48fa4b5` · `scripts/deploy.sh`.
- Crontab da VPS em `48fa4b5` · `scripts/crontab`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
- D · [docs/ARQUITETURA.md](../../docs/ARQUITETURA.md)
- K · [contexto/atas/2019-04-02-kickoff-tecnico.md](../../contexto/atas/2019-04-02-kickoff-tecnico.md)
