# ADR-012 · Migrar a produção da VPS para serviços gerenciados da AWS

- Status: Accepted
- Data: 2021-05-11
- supersedes: [ADR-004](ADR-004-hospedagem-vps.md)
- relates to: [ADR-007](ADR-007-fila-redis.md)

## Contexto

Desde 2019 a produção rodava numa única VPS ([ADR-004](ADR-004-hospedagem-vps.md)). Em 2020 o canal de arquitetura registrou a pressão sobre essa máquina: PostgreSQL apertado à tarde, SMTP lento e disco em 85%. Ao descartar SQS, Rafael escreveu: "se um dia a gente for pra lá a gente revê". Needs Input — nenhuma fonte liga esses problemas ao motivo da migração. A discussão que levou à decisão não foi exportada, e o LEIA-ME avisa que muita conversa aconteceu em call ou DM.

## Opções consideradas

Needs Input — não há registro de provedores ou arranjos comparados (outra VPS maior, outro provedor de nuvem, PaaS) nem de quem decidiu.

## Decisão

Mover a produção para a AWS com banco e Redis gerenciados. Em 2021-06-07, Rafael registrou: "a migração da VPS pra AWS terminou na sexta. RDS, ElastiCache, aplicação e worker rodando lá. a VPS desliga dia 30". A preparação começou com a configuração para rodar atrás de balanceador: proxies confiáveis e log em stderr. O deploy por SSH na VPS foi removido. O agendador passou a ter contêiner próprio no Compose, no lugar do crontab da VPS.

A data adotada é a do primeiro commit da migração. Needs Input — a data em que a decisão foi tomada não aparece nas fontes.

## Consequências positivas

- Banco e Redis passaram a ser serviços gerenciados (RDS e ElastiCache). As atualizações do RDS passaram a ser agendadas como manutenção, por exemplo a de 2024-02, com uns 10 minutos de indisponibilidade.
- A topologia passou a admitir mais de uma instância da aplicação atrás do balanceador. A segunda instância subiu em 2021-08-09 e, em 2022, o postmortem descreve duas instâncias, um contêiner de worker, ElastiCache para fila e sessões e deploy por pipeline.
- Os anexos em S3 ([ADR-013](ADR-013-anexos-s3.md)) usaram essa conta: Thiago criou em produção o bucket com bloqueio de acesso público e criptografia, e uma role só com put/get.

## Consequências negativas

- Com duas instâncias, o estado local de cada servidor (anexos em disco e sessões em arquivo) passou a falhar: 404 intermitente nos anexos e usuários deslogados em 2021-08-10. A segunda instância foi retirada até a correção.
- O limite de conexões do RDS virou restrição de desenho: em 2022 pesou contra a opção de um banco por clínica.
- Needs Input — custo da AWS em comparação com a VPS. A única menção é de 2023 e se refere à economia obtida depois da unificação do banco, não à migração.

## Evidências

A em 2020-02-12, 10h15–10h19; 2020-05-06, 14h20; 2021-06-07, 09h35; 2021-08-10, 09h12–11h08; 2021-08-12, 10h15, e 2024-02-07, 09h40. P, seção "Contexto da infraestrutura". T, opção (b). Remoção do deploy na VPS em `cad4e26`; scheduler em contêiner em `d93c79b` (`docker-compose.yml`).

- Implementação ou referência histórica em `69b2887` · `app/Http/Middleware/TrustProxies.php`.
- Script de deploy da VPS removido em `cad4e26` · `scripts/deploy.sh`.
- A · [contexto/slack/arquitetura.md](../../contexto/slack/arquitetura.md)
- P · [docs/postmortems/2022-04-12-deploy-travado.md](../../docs/postmortems/2022-04-12-deploy-travado.md)
- T · [contexto/atas/2022-05-20-reuniao-tenancy.md](../../contexto/atas/2022-05-20-reuniao-tenancy.md)
