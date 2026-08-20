# spec-driven-python-api

Projeto educacional para demonstrar desenvolvimento de software orientado a
especificacoes utilizando IA, GitHub Spec Kit, Python, FastAPI e Git.

## Objetivo

Construir uma API simples que disponibiliza:

```http
GET /ceps/{cep}
```

A API recebe um CEP brasileiro, consulta a BrasilAPI CEP v1 e retorna dados de
endereco normalizados.

O foco principal deste repositorio e demonstrar o processo de desenvolvimento
orientado a especificacoes e o uso responsavel de IA durante o desenvolvimento.

## Funcionalidade implementada

Um CEP valido deve conter exatamente 8 digitos numericos.

Resposta de sucesso:

```json
{
  "cep": "01001000",
  "state": "SP",
  "city": "Sao Paulo",
  "neighborhood": "Se",
  "street": "Praca da Se"
}
```

A resposta publica contem somente:

- `cep`
- `state`
- `city`
- `neighborhood`
- `street`

Campos como `neighborhood` e `street` podem ser retornados como strings vazias
quando o CEP existe, mas esses detalhes nao estao disponiveis.

## Comportamentos HTTP

- `200`: CEP encontrado
- `400`: formato de CEP invalido
- `404`: CEP corretamente formatado, mas inexistente
- `502`: falha de comunicacao com o provedor ou resposta inesperada
- `504`: timeout do provedor

Respostas de erro contem `error` e `message` e nao expoem detalhes internos da
implementacao.

## Requisitos

- Python 3.12 ou superior
- uv

## Instalacao

```powershell
uv sync
```

## Executando os testes

```powershell
uv run pytest
```

Se `uv` nao estiver disponivel no PATH, mas o ambiente virtual local ja existir:

```powershell
.venv\Scripts\python.exe -m pytest
```

Os testes automatizados nao dependem de chamadas reais a BrasilAPI.

## Executando a API

```powershell
uv run fastapi dev app/main.py
```

Exemplo:

```powershell
Invoke-RestMethod http://127.0.0.1:8000/ceps/01001000
```

## Acompanhando o desenvolvimento

Este projeto foi construido passo a passo para demonstrar o uso de IA e
desenvolvimento orientado por especificacoes.

O historico completo das decisoes, comandos e etapas esta disponivel em:

[DEVELOPMENT_LOG.md](./DEVELOPMENT_LOG.md)

Tambem e possivel acompanhar a evolucao atraves do historico de commits do Git.

## Artefatos Spec Kit

- [Constituicao do projeto](./.specify/memory/constitution.md)
- [Especificacao da feature](./specs/001-cep-lookup/spec.md)
- [Plano tecnico](./specs/001-cep-lookup/plan.md)
- [Tarefas de implementacao](./specs/001-cep-lookup/tasks.md)
- [Quickstart da feature](./specs/001-cep-lookup/quickstart.md)
- [Contrato OpenAPI](./specs/001-cep-lookup/contracts/openapi.yaml)

## Status

Feature principal implementada e validada com testes automatizados.
