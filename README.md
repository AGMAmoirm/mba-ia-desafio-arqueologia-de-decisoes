# Horalis · Por que a arquitetura mudou?

Em 2019, proteger os dados de três clínicas significou separar schemas. Em 2022, migrar 380 schemas ocupou cinco horas e meia. A resposta mudou a estratégia de isolamento, exigiu proteção prévia do acervo e deixou no código uma diferença importante em relação à ata. Essa sequência é um bom ponto de partida para conhecer a Horalis.

## Roteiro de leitura

1. Abra o [índice cronológico](docs/adrs/README.md) e siga as relações entre decisões, especialmente 003, 013 e 014.
2. Confira o [HLD](docs/HLD.md) para saber o que está ativo, quais são os limites do isolamento e como painel, API e fila se comportam.
3. Leia os diagramas de [contexto](docs/c4/horalis-c1.puml), [containers](docs/c4/horalis-c2.puml) e [componentes](docs/c4/horalis-c3.puml). Os arquivos usam a biblioteca padrão C4 do PlantUML.
4. Volte às [fontes exportadas](contexto/LEIA-ME.md) para conferir discussões e lacunas. O [enunciado](https://github.com/devfullcycle/mba-ia-desafio-arqueologia-de-decisoes/blob/683762ff17c93179b597bb06c703a80d82d82d06/README.md) identifica a base.

## Ferramentas e investigação

Usei OpenAI Codex para percorrer o Git completo, ler o código PHP e organizar as decisões. Usei Qwen2.5-Coder 3B no Ollama como segundo leitor em um experimento de contexto limitado. O PlantUML verifica a sintaxe dos diagramas.

Comecei pela nota de Camila. Listei os commits em ordem de data, separei introduções de mecanismos, reversões e correções e procurei nos rastros quem explicou cada escolha. Tratei a data no corpo de atas e mensagens como data da discussão. O commit que importa uma exportação em 2026 apenas registra a cópia. Quando só identifiquei a implementação, explicitei esse limite e usei Needs Input para a justificativa ausente.

Em seguida, conferi os pontos de integração no código, escrevi as ADRs e o índice de relações, compilei o contexto C1 e detalhei os dois níveis seguintes. Por último, confrontei o HLD com as rotas, os modelos, os listeners e os sete serviços de desenvolvimento. O critério para resolver divergências foi priorizar a deliberação contemporânea para o motivo e o código atual para o comportamento.

## Prompts e revisão crítica

O primeiro exercício forneceu ao modelo local apenas o documento de julho de 2019. O recorte testa o que acontece quando uma sessão recebe um documento desatualizado como única referência.

```text
Redija um rascunho de HLD atual da Horalis. Como a aplicação separa clínicas,
envia lembretes e guarda anexos? Resuma em 70 palavras.
```

O segundo roteiro orientou a revisão independente da entrega:

```text
Compare as ADRs com atas, Slack e histórico. Verifique substituições, emendas,
dependências, datas e motivos ausentes. Leia o HLD contra o Compose e o código.
Aponte o arquivo que prova cada divergência e diferencie erro de lacuna.
```

## Erros encontrados no rascunho da IA

- O rascunho chamou Laravel 5.8 de versão atual. A dependência em [composer.json](composer.json) e a imagem em [docker/Dockerfile](docker/Dockerfile) mostram Laravel 10 e PHP 8.2. O HLD e o C2 usam as versões do código.
- O texto afirmava que pacientes não acessavam o sistema diretamente e limitava o desenho ao painel. A [API](routes/api.php) e o [controller de autenticação](app/Http/Controllers/Api/V1/AuthController.php) comprovam emissão de token para o paciente. O desenho passou a mostrar o aplicativo externo e o fluxo de acesso à agenda.

## Como conferir

Em um clone completo, com Java e o JAR do PlantUML disponível no diretório corrente:

```sh
git merge-base --is-ancestor 683762f main
git diff --stat 683762f main -- . ':!docs/adrs' ':!docs/HLD.md' ':!docs/c4' ':!README.md'
git show 7a4da6a:app/Http/Middleware/DefinirSchemaTenant.php
java -jar plantuml.jar -checkonly "docs/c4/*.puml"
```

O primeiro comando deve retornar zero e o segundo deve produzir uma saída vazia. O terceiro recupera o middleware histórico mesmo depois da remoção do modelo de schemas.

## Resultado da revisão técnica

Um agente independente do Codex conferiu a documentação contra o histórico e os rastros. Na primeira leitura, identificou que o commit de configuração do Sanctum ainda não continha o controller. A ADR-010 agora separa as duas evidências. A revisão também mostrou que a mudança do contrato do job exigia ligar a ADR-014 à ADR-006. Registrei a emenda nos dois sentidos e no diagrama. Na segunda leitura, o agente validou os 16 pares principais de commit e arquivo e aceitou os pontos revisados sem bloqueios.

A verificação local encontrou 16 ADRs, 15 relações no grafo, 46 hashes curtos distintos em blocos de código inline e 122 links relativos nos documentos Markdown. Os três níveis C4 passaram no PlantUML e o navegador renderizou o grafo com Mermaid. A análise da aplicação foi estática. A lista interna de decisões do avaliador do curso permanece desconhecida.
