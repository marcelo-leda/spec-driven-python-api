# Passo a passo do desenvolvimento

Este documento registra a evolução do projeto `spec-driven-python-api`.

O objetivo é permitir que o projeto seja estudado de três formas complementares:

* pelo código-fonte;
* pelo histórico de commits do Git;
* por este passo a passo.

Cada etapa explica o que foi feito, por que a decisão foi tomada e quais comandos foram utilizados.

---

## Passo 1 — Inicialização do repositório

### Objetivo

Criar a estrutura mínima do projeto antes da introdução de frameworks, ferramentas de IA ou implementação da API.

### Arquivos criados

```text
.gitignore
README.md
pyproject.toml
```

### Comandos principais

```powershell
mkdir spec-driven-python-api
cd spec-driven-python-api

git init
```

O `pyproject.toml` foi criado apenas com os metadados básicos do projeto e sem dependências.

Neste momento ainda não existia código da aplicação.

### Por que começar assim?

O objetivo é manter o histórico do Git simples e didático.

Isso permite visualizar claramente quando cada tecnologia ou decisão foi introduzida no projeto.

### Commit

```text
chore: initialize project repository
```

---

## Passo 2 — Configuração do ambiente Python

### Objetivo

Preparar o ambiente Python e adicionar o FastAPI como framework da aplicação.

### Python

O projeto utiliza Python 3.12.

A versão foi definida através do `uv`:

```powershell
uv python pin 3.12
```

Isso criou:

```text
.python-version
```

### Ambiente virtual

O ambiente do projeto foi criado e sincronizado com:

```powershell
uv sync
```

O `uv` utiliza:

```text
.venv/
```

como ambiente virtual local.

Esse diretório não é versionado pelo Git.

### FastAPI

O FastAPI foi adicionado como dependência do projeto:

```powershell
uv add "fastapi[standard]"
```

O comando atualizou:

```text
pyproject.toml
uv.lock
```

O `pyproject.toml` declara as dependências utilizadas pelo projeto.

O `uv.lock` registra as versões resolvidas dessas dependências para permitir a reprodução do ambiente.

### Verificação

O ambiente pode ser verificado com:

```powershell
uv run python --version
uv run fastapi --help
```

Ainda não existe código da API.

A implementação será criada somente depois da definição das especificações.

### Commit

```text
chore: configure Python environment and FastAPI
```

---

## Passo 3 — Configuração do GitHub Spec Kit

### Objetivo

Adicionar o GitHub Spec Kit ao fluxo de desenvolvimento.

O Spec Kit será utilizado para conduzir o desenvolvimento orientado por especificações antes da implementação do endpoint.

A aplicação terá apenas uma funcionalidade:

```http
GET /ceps/{cep}
```

Entretanto, essa funcionalidade ainda não será implementada neste passo.

### Instalação do Specify CLI

O CLI do Spec Kit é instalado como uma ferramenta do ambiente de desenvolvimento:

```powershell
uv tool install specify-cli
```

Ele não é uma dependência da aplicação e, portanto, não é adicionado ao `pyproject.toml`.

### Verificação

```powershell
specify version
```

### Inicialização

Como o projeto já existe, o Spec Kit é inicializado no diretório atual:

```powershell
specify init . --script ps
```

Durante a inicialização deve ser selecionado o agente de IA que será utilizado no desenvolvimento.

Como o projeto está sendo desenvolvido no Windows/PowerShell, os scripts do Spec Kit são configurados na variante PowerShell.

### Resultado esperado

A inicialização adiciona ao projeto a estrutura utilizada pelo Spec Kit, incluindo:

```text
.specify/
```

Também poderão ser criados diretórios específicos para o agente de IA escolhido.

Esses arquivos fazem parte do projeto e devem permanecer versionados no Git.

### Verificação

Após a inicialização:

```powershell
specify integration list
git status
```

Neste estágio ainda não existe implementação do endpoint.

O próximo passo será definir os princípios do projeto através da Constituição do Spec Kit.

### Commit

```text
chore: initialize GitHub Spec Kit
```

---

## Passo 4 — Criação da Constituição do projeto

### Objetivo

Definir os princípios que governam especificações, planos, tarefas,
implementação, testes, documentação e uso de IA neste projeto educacional.

### Arquivos atualizados

```text
.specify/memory/constitution.md
.specify/templates/plan-template.md
.specify/templates/tasks-template.md
DEVELOPMENT_LOG.md
```

### Decisões principais

A Constituição foi criada na versão `1.0.0` com foco em:

* clareza educacional;
* desenvolvimento specification-first;
* simplicidade e YAGNI;
* testes automatizados;
* confiabilidade ao integrar serviços externos;
* qualidade de código Python;
* rastreabilidade por documentação e Git;
* revisão humana de artefatos gerados por IA.

Os templates do Spec Kit também foram ajustados para refletir esses princípios.
Em especial, o template de plano agora inclui gates constitucionais explícitos e
o template de tarefas trata testes automatizados como obrigatórios para o
comportamento da aplicação.

### Por que isso importa?

Como o objetivo do repositório é ensinar desenvolvimento orientado por
especificações com apoio de IA, os princípios precisam ser visíveis antes da
primeira implementação.

Isso evita que a API seja criada diretamente no código sem antes passar por
especificação, planejamento, tarefas revisadas e critérios de teste.

### Commit sugerido

```text
docs: establish project constitution
```

---

## Passo 5 — Especificação funcional da consulta de CEP

### Objetivo

Criar a especificação funcional da única funcionalidade da API:

```http
GET /ceps/{cep}
```

A funcionalidade permite que um consumidor informe um CEP brasileiro e receba
dados de endereço normalizados obtidos a partir de um provedor externo de dados
de CEP.

### Arquivos criados

```text
specs/001-cep-lookup/spec.md
specs/001-cep-lookup/checklists/requirements.md
.specify/feature.json
```

### Decisões principais

A especificação foi mantida independente de tecnologia. Ela descreve o que a API
deve fazer e por que esse comportamento importa, sem definir detalhes de Python,
FastAPI, bibliotecas HTTP, provedor específico, estrutura de pastas, classes ou
módulos.

Foram definidos cenários para:

* consulta bem-sucedida de CEP existente;
* rejeição de CEP com formato inválido antes de consulta externa;
* CEP corretamente formatado, mas inexistente;
* falhas e timeouts do provedor externo;
* CEP existente com campos de endereço indisponíveis.

### Validação

Também foi criada uma checklist de qualidade da especificação em:

```text
specs/001-cep-lookup/checklists/requirements.md
```

Todos os itens da checklist foram marcados como concluídos, e a especificação
ficou pronta para a fase de planejamento.

### Commit 

```text
docs: specify cep lookup feature
```

### Revisão da especificação

Após revisão, a especificação foi refinada para deixar explícitos pontos que
poderiam gerar ambiguidade durante o planejamento e a implementação:

* CEP válido significa exatamente 8 caracteres, todos numéricos;
* a resposta de sucesso possui formato JSON com `cep`, `state`, `city`,
  `neighborhood` e `street`;
* `neighborhood` e `street` podem estar indisponíveis para um CEP existente e,
  nesse caso, devem ser retornados como strings vazias;
* campos incompletos não devem ser tratados automaticamente como CEP inexistente;
* os erros foram diferenciados entre validação, não encontrado, falha do
  provedor, timeout e resposta inesperada do provedor.


---

## Passo 6 — Clarificação da especificação

### Objetivo

Revisar a especificação inicial da consulta de CEP e eliminar ambiguidades
relevantes antes da criação do plano técnico.

O Spec Kit oferece um fluxo estruturado de clarificação que analisa a
especificação atual, faz perguntas sobre pontos indefinidos e registra as
decisões tomadas.

### Comando utilizado

Como o projeto utiliza Codex em skills mode:

```text
$speckit-clarify

### Clarificações antes do planejamento

Antes da fase de planejamento técnico, a especificação foi revisada com o fluxo
de clarificação do Spec Kit para reduzir ambiguidades importantes.

Foram registradas as seguintes decisões:

* consulta bem-sucedida retorna HTTP `200`;
* CEP inválido retorna HTTP `400`;
* CEP inexistente retorna HTTP `404`;
* falha de comunicação com o provedor ou resposta inesperada retorna HTTP `502`;
* timeout do provedor retorna HTTP `504`;
* respostas de erro sempre incluem `error` e `message`.

---

## Passo 7 — Planejamento técnico da consulta de CEP

### Objetivo

Criar o plano técnico da funcionalidade `GET /ceps/{cep}` antes de implementar
código.

### Arquivos criados

```text
specs/001-cep-lookup/plan.md
specs/001-cep-lookup/research.md
specs/001-cep-lookup/data-model.md
specs/001-cep-lookup/contracts/openapi.yaml
specs/001-cep-lookup/quickstart.md
```

### Arquivos atualizados

```text
specs/001-cep-lookup/spec.md
specs/001-cep-lookup/checklists/requirements.md
AGENTS.md
DEVELOPMENT_LOG.md
```

### Decisões principais

O planejamento manteve a arquitetura intencionalmente pequena:

```text
app/
  __init__.py
  main.py
  models.py
  brasil_api.py

tests/
  test_ceps.py
```

As responsabilidades foram separadas apenas onde isso ajuda a leitura e os
testes:

* `main.py`: aplicação, rota `GET /ceps/{cep}`, validação local do CEP e
  mapeamento das respostas HTTP;
* `models.py`: modelo público de resposta da API;
* `brasil_api.py`: comunicação com a BrasilAPI e tradução de falhas externas;
* `tests/test_ceps.py`: testes do comportamento público da API sem depender de
  chamadas reais à BrasilAPI.

### Integração externa

O plano usa a BrasilAPI CEP v1:

```text
https://brasilapi.com.br/api/cep/v1/{cep}
```

A decisão foi usar chamadas assíncronas com HTTPX e timeout explícito de 5
segundos.

### Alinhamento de contrato

Durante o planejamento, o comportamento de falha externa foi alinhado com a
instrução mais recente:

* `200`: CEP encontrado;
* `400`: formato de CEP inválido;
* `404`: CEP corretamente formatado, mas inexistente;
* `502`: falha de comunicação com o provedor ou resposta inesperada;
* `504`: timeout do provedor.

Não haverá retries, banco de dados, cache, autenticação, Docker, jobs em
background, repository pattern, CQRS, camadas DDD, factories, interfaces
genéricas ou endpoints adicionais.

### Commit sugerido

```text
docs: plan cep lookup implementation
```

---

## Passo 8 — Geração das tarefas de implementação

### Objetivo

Gerar a lista de tarefas executáveis para implementar a funcionalidade
`GET /ceps/{cep}` sem escrever código ainda.

### Arquivo criado

```text
specs/001-cep-lookup/tasks.md
```

### Decisões principais

A lista foi mantida pequena e organizada por histórias de usuário:

* US1: consulta bem-sucedida de CEP existente;
* US2: rejeição local de CEP inválido antes de consulta externa;
* US3: tratamento de CEP inexistente, falha do provedor, timeout e resposta
  inesperada.

Como a Constituição exige testes automatizados, cada história possui tarefas de
teste antes das tarefas de implementação correspondentes.

As tarefas preservam a arquitetura planejada:

```text
app/
  __init__.py
  main.py
  models.py
  brasil_api.py

tests/
  test_ceps.py
```

Nenhuma tarefa adiciona banco de dados, cache, autenticação, Docker, retries,
camadas DDD, repository pattern, CQRS, factories, interfaces genéricas ou
endpoints adicionais.

### Commit sugerido

```text
docs: add cep lookup implementation tasks
```

---

## Passo 9 — Análise de consistência

### Objetivo

Validar a consistência entre os artefatos produzidos antes de permitir o
início da implementação.

Nesta etapa, o Spec Kit analisa principalmente:

- constituição;
- especificação;
- clarificações;
- plano técnico;
- tarefas.

### Comando utilizado

Como o projeto utiliza Codex em skills mode:

```text
[$speckit-analyze](...S\spec-driven-python-api\.agents\skills\speckit-analyze\SKILL.md)
```

### Resultado da análise

A análise não encontrou problemas críticos que bloqueassem a implementação.

Foram identificados ajustes de cobertura e clareza em `tasks.md`:

- verificar explicitamente que `GET /ceps/{cep}` funciona sem autenticação;
- garantir mensagens seguras nos erros `400` e `404`;
- deixar claro que dependências adicionadas com `uv add` mantêm
  `pyproject.toml` e `uv.lock` sincronizados;
- esclarecer que os test doubles da BrasilAPI serão preparados antes e
  conectados após a dependência FastAPI existir.

### Arquivo atualizado

```text
specs/001-cep-lookup/tasks.md
```

### Commit 

```text
docs: record consistency analysis
```

---

## Passo 10 — Implementação da consulta de CEP

### Objetivo

Implementar a funcionalidade `GET /ceps/{cep}` seguindo a especificação, o
plano técnico, as tarefas e a Constituição do projeto.

### Arquivos criados

```text
app/__init__.py
app/main.py
app/models.py
app/brasil_api.py
tests/test_ceps.py
```

### Arquivos atualizados

```text
pyproject.toml
uv.lock
.gitignore
specs/001-cep-lookup/tasks.md
specs/001-cep-lookup/quickstart.md
DEVELOPMENT_LOG.md
```

### Decisões principais

A implementação manteve a estrutura pequena aprovada no planejamento:

* `app/main.py`: aplicação FastAPI, rota `GET /ceps/{cep}`, validação local do
  CEP e mapeamento das respostas HTTP;
* `app/models.py`: modelo público da resposta de CEP;
* `app/brasil_api.py`: comunicação assíncrona com a BrasilAPI CEP v1 usando
  HTTPX e timeout explícito de 5 segundos;
* `tests/test_ceps.py`: testes do comportamento público da API usando test
  doubles, sem chamadas reais à BrasilAPI.

Foram preservados os comportamentos HTTP definidos nos artefatos:

* `200`: CEP encontrado;
* `400`: formato de CEP inválido;
* `404`: CEP corretamente formatado, mas inexistente;
* `502`: falha de comunicação com o provedor ou resposta inesperada;
* `504`: timeout do provedor.

### Validação

Os testes automatizados foram executados com:

```powershell
.venv\Scripts\python.exe -m pytest
```

Resultado:

```text
11 passed
```

Os testes verificam:

* resposta pública com apenas `cep`, `state`, `city`, `neighborhood` e `street`;
* campos `neighborhood` e `street` como strings vazias quando indisponíveis;
* rejeição local de CEP inválido antes de consulta externa;
* respostas de erro com `error` e `message`;
* ausência de detalhes internos nos erros;
* falha, timeout e resposta inesperada do provedor sem chamadas reais à
  BrasilAPI.

### Commit 

```text
feat: implement cep lookup endpoint
```

---

## Passo 11 — Convergência e validação final

### Objetivo

Validar que a implementação final corresponde aos requisitos, ao plano
técnico e às tarefas aprovadas antes do encerramento da feature.

### Comando utilizado

Como o projeto utiliza Codex em skills mode:

```text
[$speckit-converge](...\spec-driven-python-api\.agents\skills\speckit-converge\SKILL.md)
```

### Resultado

A análise de convergência não encontrou lacunas entre a implementação e os
artefatos aprovados.

Foram verificados:

* requisitos funcionais;
* critérios de sucesso;
* cenários de aceitação;
* decisões do plano técnico;
* tarefas concluídas;
* princípios da Constituição do projeto.

Nenhuma nova tarefa de convergência precisou ser adicionada a
`specs/001-cep-lookup/tasks.md`.

### Validação final

Os testes automatizados foram executados novamente com:

```powershell
.venv\Scripts\python.exe -m pytest
```

Resultado:

```text
11 passed
```

### Commit

```text
docs: record final convergence validation
```
