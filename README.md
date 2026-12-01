API de Chamados de Suporte

Estudante: Jefferson da Rocha Teodoro

Objetivo
API em Python com Flask, gerenciada com uv, para cadastro, listagem e consulta de chamados de suporte armazenados em memória.

Instalação das Dependências
Com o uv instalado no ambiente, execute:

uv sync --locked

Como Executar
Para iniciar o servidor localmente ou no GitHub Codespaces:

uv run flask --app app run --host=0.0.0.0 --port=5000

Endpoints Disponíveis
- GET / : verifica o funcionamento da API (retorna 200).
- POST /chamados : cadastra um novo chamado em memória com id único e status inicial "aberto" (retorna 201).
- GET /chamados : lista todos os chamados cadastrados ou retorna [] caso não haja registros (retorna 200).
- GET /chamados/{id} : consulta um chamado pelo identificador (retorna 200 ou 404 se não encontrado).

Exemplo de Cadastro (POST /chamados)
Requisição via terminal:

curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'

Resposta esperada (HTTP 201):
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}