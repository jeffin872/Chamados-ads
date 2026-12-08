API de Chamados de Suporte

Estudante: Jefferson da Rocha Teodoro

Objetivo
API em Python com Flask, gerenciada com uv e documentada com Flasgger (Swagger 2.0), contendo o CRUD completo de chamados de suporte armazenados em memória.

Instalação das Dependências
Com o uv instalado no ambiente, execute:

uv sync --locked

Como Executar
Para iniciar o servidor localmente ou no GitHub Codespaces:

uv run flask --app app run --host=0.0.0.0 --port=5000

Documentação da API (Flasgger / Swagger 2.0)
Com a aplicação em execução, acesse:
- Interface Swagger UI: http://localhost:5000/apidocs/
- Especificação OpenAPI/Swagger JSON: http://localhost:5000/apispec_1.json

Endpoints Disponíveis
- GET / : verifica o funcionamento da API (HTTP 200).
- POST /chamados : cadastra um novo chamado em memória com id único e status inicial "aberto" (HTTP 201).
- GET /chamados : lista todos os chamados cadastrados ou retorna [] se não houver registros (HTTP 200).
- GET /chamados/{id} : consulta um chamado pelo identificador (HTTP 200 ou 404).
- PUT /chamados/{id} : atualiza titulo, descricao, solicitante, status e prioridade preservando o id (HTTP 200 ou 404).
- DELETE /chamados/{id} : remove um chamado pelo identificador sem corpo na resposta (HTTP 204 ou 404).

Registro de Testes
O roteiro de testes manuais realizados pela Swagger UI está documentado no arquivo TESTES.md.