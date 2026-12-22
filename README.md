# Horalis · Por que a arquitetura mudou?

Em 2019, proteger os dados de três clínicas significou separar schemas. Em 2022, migrar 380 schemas ocupou cinco horas e meia. A resposta mudou a estratégia de isolamento, exigiu proteção prévia do acervo e deixou no código uma diferença importante em relação à ata. Essa sequência é um bom ponto de partida para conhecer a Horalis.

## Roteiro de leitura

1. Abra o [índice cronológico](docs/adrs/README.md) e siga as relações entre decisões, especialmente as ADRs 003, 014 e 015 (isolamento) e as ADRs 004, 012 e 013 (hospedagem e anexos).
2. Confira o [HLD](docs/HLD.md) para saber o que está ativo, como é a implantação na AWS, quais são os limites do isolamento e como painel, API e fila se comportam.
3. Leia os diagramas de [contexto](docs/c4/horalis-c1.puml), [containers](docs/c4/horalis-c2.puml) e [componentes](docs/c4/horalis-c3.puml). Os arquivos usam a biblioteca padrão C4 do PlantUML.
4. Volte às [fontes exportadas](contexto/LEIA-ME.md) para conferir discussões e lacunas. O [enunciado](https://github.com/devfullcycle/mba-ia-desafio-arqueologia-de-decisoes/blob/683762ff17c93179b597bb06c703a80d82d82d06/README.md) identifica a base.

## Ferramentas de IA e papel de cada uma

| Ferramenta | Papel |
|---|---|
| OpenAI Codex (agente com acesso ao terminal e ao repositório) | 19/12/2026: percorreu o Git completo, leu o código PHP e os rastros, rascunhou ADRs, índice, HLD e C4 e criou um subagente revisor que conferiu evidências e relações. |
| Qwen2.5-Coder 3B (Ollama, local) | 19/12/2026: experimento controlado. Recebeu só o `docs/ARQUITETURA.md` de 2019, para mostrar o que acontece quando uma sessão de IA trata um documento antigo como vigente. |
| Claude Code (agente com acesso ao repositório) | 21/12/2026: ciclo de correção a partir de uma avaliação estruturada da entrega. Incluiu as ADRs de hospedagem, a implantação em produção no HLD e no C2, a divergência rotulada na ADR-015, os candidatos descartados e o script de verificação. |
| PlantUML 1.2026.10 (JAR oficial) e Java 21 | Conferem a sintaxe dos três níveis C4 com `-checkonly`. |

## Como a investigação foi organizada

1. **Rastros primeiro.** Comecei pela nota de Camila (`contexto/LEIA-ME.md`), que avisa o que se perdeu. Em seguida li as atas, o e-mail da DPO, os dois canais do Slack, o `docs/ARQUITETURA.md` de 2019 e o postmortem de 2022.
2. **Histórico em ordem de data.** Listei os commits em ordem cronológica e separei introduções de mecanismos, reversões, upgrades e correções. Para cada mecanismo, procurei nos rastros quem explicou a escolha. Tratei a data do corpo de atas e mensagens como data da discussão. O commit de 2026 que importa a exportação só registra a cópia.
3. **ADRs.** Uma decisão por ADR. Quando só havia implementação, a data é a da primeira evidência, a ADR diz isso e o porquê ausente ficou como `Needs Input`. Quando as fontes divergem, a ADR registra as duas versões e a fonte adotada.
4. **Índice.** Linha do tempo, grafo Mermaid gerado a partir dos metadados de relação e candidatos descartados pela regra dos 3 Es.
5. **HLD e C4 do HEAD.** Conferi rotas, modelos, listeners, configuração e os sete serviços do Compose. A implantação em produção vem só dos rastros, porque não há infraestrutura como código. Compilei o C1 assim que ficou pronto e depois detalhei C2 e C3.
6. **Verificação.** O script [`docs/adrs/verificar_adrs.py`](docs/adrs/verificar_adrs.py) e o `-checkonly` do PlantUML conferem a entrega ([Como conferir](#como-conferir)).

Critério para divergências: a deliberação contemporânea vale para o motivo, e o código atual vale para o comportamento.

## Prompts

**Origem dos prompts.** O log local da sessão do Codex (`~/.codex/sessions/2026/12/19/`) mostra que as instruções humanas foram curtas ("Vamos seguir") e que as mensagens do agente principal para o subagente revisor ficaram cifradas. Essas mensagens não podem ser reproduzidas literalmente. Por isso a seção mostra (a) prompts reais, copiados do log ou da sessão de correção, e (b) **modelos de prompt recomendados**, reconstruídos a partir do que a investigação precisou. Os modelos **não** são cópia de prompts usados.

**(a.1) Prompt real enviado ao Qwen 3B, junto com o `docs/ARQUITETURA.md`** (comando registrado no log do Codex, 19/12/2026):

```text
Redija um rascunho de HLD atual da Horalis. Como a aplicação separa clínicas,
envia lembretes e guarda anexos? Resuma em 70 palavras.
```

**(a.2) Instrução real do ciclo de correção** (Claude Code, 21/12/2026, trecho literal):

```text
Corrija 04.11-01 (ADRs de hospedagem VPS→AWS com evidências reais dos rastros em contexto/ e commits 48fa4b5, 69b2887, cad4e26, d93c79b; respeite limite de 16 ADRs do enunciado — se já há 16, avalie fundir/repensar e justifique; renumeração cronológica, índice, Mermaid, relações nos dois sentidos), -02..-07. Verifique por script hashes (git cat-file -e), caminhos e links.
```

**(b.1) Modelo recomendado para minerar decisões:**

```text
Leia contexto/LEIA-ME.md, as atas, o e-mail e os dois canais do Slack. Liste as
decisões arquiteturais com: data da discussão, quem decidiu, alternativas citadas e
o commit que implementa (use git log --reverse). Se uma decisão só aparece no
código, marque "sem rastro". Se um motivo não estiver escrito em nenhuma fonte,
responda "Needs Input" e diga o que falta. Não complete lacunas com suposições.
```

**(b.2) Modelo recomendado para revisar uma ADR:**

```text
Para a ADR abaixo, confira: (1) cada hash existe (git cat-file -e) e toca o arquivo
citado (git show --stat); (2) a data coincide com um commit ou rastro citado;
(3) cada motivo e alternativa tem trecho de fonte; (4) relações supersedes/amends
aparecem nas duas ADRs. Aponte o arquivo que prova cada problema e separe erro de
lacuna.
```

## Erros da IA que foram pegos

| # | Erro | Como foi percebido (evidência) | Correção |
|---|---|---|---|
| 1 | O Codex citou `4381c6b` como evidência do controller de login do app. Esse commit só instala o Sanctum: `app/Http/Controllers/Api/V1/AuthController.php` nasce em `e75f608`. | Revisão pelo subagente, com `git show --stat 4381c6b` e `git log -- app/Http/Controllers/Api/V1/AuthController.php` | A [ADR-011](docs/adrs/ADR-011-tokens-sanctum.md) separa as duas evidências: configuração em `4381c6b` e emissão do token em `e75f608`. |
| 2 | O Codex não percebeu que a unificação mudou o contrato do job de lembrete. A ata previa `tenant_id` no payload, mas `827b1b7` deixou só o `agendamentoId`. | Comparação da [ata de 2022](contexto/atas/2022-05-20-reuniao-tenancy.md) com `git show 827b1b7 -- app/Jobs/EnviarLembreteAgendamento.php` | Emenda registrada nos dois sentidos (ADR-015 `amends` ADR-007) e `Needs Input` para o motivo do desvio. O risco foi para o HLD. |
| 3 | A ADR da API justificava a versão na URL, mas omitia que o plano de 2019 previa GraphQL. | `docs/ARQUITETURA.md`, seção "Próximos passos" | A [ADR-010](docs/adrs/ADR-010-api-rest-versionada.md) cita o plano e marca `Needs Input` para o motivo de REST ter prevalecido. |
| 4 | O Codex deixou fora a decisão de hospedagem: a VPS de 2019 e a migração para a AWS em 2021. A primeira versão do HLD e do C2 só mostrava o Compose. | Avaliação estruturada da entrega, conferida em `contexto/slack/arquitetura.md` (2021-06-07: "a migração da VPS pra AWS terminou na sexta") e em `48fa4b5`, `69b2887`, `cad4e26` e `d93c79b` | Novas [ADR-004](docs/adrs/ADR-004-hospedagem-vps.md) (Superseded) e [ADR-012](docs/adrs/ADR-012-migracao-para-aws.md) (Accepted, com `Needs Input` para motivo e alternativas). Seção de implantação em produção no HLD e tecnologias de produção no C2. As demais ADRs foram renumeradas; o índice explica a troca. |
| 5 | Experimento com o Qwen 3B: o rascunho chamou o Laravel 5.8 de versão atual e disse que pacientes não acessam o sistema. | [composer.json](composer.json) e [docker/Dockerfile](docker/Dockerfile) mostram Laravel 10 e PHP 8.2; [routes/api.php](routes/api.php) e o [AuthController](app/Http/Controllers/Api/V1/AuthController.php) emitem token para o paciente | O HLD e o C2 usam as versões do código e mostram o app do paciente. O experimento ilustra o risco que motiva o desafio: um documento de 2019 tratado como vigente. |

## Ciclos e commits

| Ciclo | Data | O que entrou | Registro |
|---|---|---|---|
| 1 | 2026-12-19 | 16 ADRs, índice, HLD, C4 e README, com as correções 1 a 3 do revisor aplicadas antes do commit | `6fbdcc3` (commit único) |
| 2 | 2026-12-21 | Correções da avaliação estruturada: hospedagem, implantação em produção, divergência rotulada, candidatos descartados, alias do C1 e script de verificação | alterações atuais, ainda sem commit |

A primeira entrega foi um commit único. O histórico não foi reescrito. Daqui em diante, o plano é um commit por etapa (ADRs, índice, HLD, C4, README).

## Como conferir

Num clone completo (sem `--depth`), com Python 3, Java e o JAR oficial do PlantUML:

```sh
git merge-base --is-ancestor 683762f main && echo ancestral-ok
git diff --stat 683762f main -- . ':!docs/adrs' ':!docs/HLD.md' ':!docs/c4' ':!README.md'
java -jar plantuml.jar -checkonly "docs/c4/*.puml"
python3 docs/adrs/verificar_adrs.py plantuml.jar
git show 7a4da6a:app/Http/Middleware/DefinirSchemaTenant.php
```

O `git diff` deve sair vazio. O script confere a quantidade, a numeração e a ordem das ADRs, os status e as datas, as seções, se cada hash existe (`git cat-file -e`), se cada caminho existe no HEAD ou na `main`, as relações nos dois sentidos, o Mermaid contra os metadados, os candidatos descartados, os links do HLD para as ADRs vigentes, todos os links relativos e as restrições de pasta. O último comando recupera o middleware do modelo de schemas, removido em 2022.

Execução real em 2026-12-21, no working tree do ciclo 2: `python docs/adrs/verificar_adrs.py .git/ensaio/plantuml.jar` terminou com `0 falha(s)`. Foram 16 ADRs, 62 hashes, 20 caminhos, 16 setas no Mermaid iguais aos metadados, 10 candidatos descartados, as 12 ADRs vigentes linkadas no HLD e 150 links. O `-checkonly` do PlantUML 1.2026.10 terminou com código 0. A análise da aplicação foi estática. A lista interna do avaliador do curso não é conhecida.
