from flask import Flask, jsonify, request
from flasgger import Swagger

app = Flask(__name__)
app.json.ensure_ascii = False

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST em Flask para gerenciamento de chamados de suporte em memória.",
        "version": "1.0.0",
    },
}

swagger = Swagger(app, template=swagger_template)

chamados = []
proximo_id = 1


@app.get("/")
def index():
    """Verificar status da API
    Retorna uma mensagem indicando que a API de chamados está em funcionamento.
    ---
    tags:
      - Status
    produces:
      - application/json
    responses:
      200:
        description: API em funcionamento
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: API de chamados em funcionamento
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.post("/chamados")
def criar_chamado():
    """Cadastrar um novo chamado
    Cria um chamado em memória com identificador único gerado automaticamente e status inicial aberto.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        description: Dados necessários para cadastrar um chamado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
    responses:
      201:
        description: Chamado cadastrado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
    """
    global proximo_id
    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados.append(chamado)
    proximo_id += 1

    return jsonify(chamado), 201


@app.get("/chamados")
def listar_chamados():
    """Listar todos os chamados
    Retorna uma lista com todos os chamados cadastrados em memória ou um array vazio caso não existam registros.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    responses:
      200:
        description: Lista de chamados cadastrados
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: Impressora sem conexão
              descricao:
                type: string
                example: A impressora do laboratório não aparece na rede.
              solicitante:
                type: string
                example: Ana
              prioridade:
                type: string
                example: media
              status:
                type: string
                example: aberto
    """
    return jsonify(chamados), 200


@app.get("/chamados/<int:id>")
def obter_chamado(id):
    """Consultar chamado por identificador
    Busca e retorna os dados de um chamado específico a partir do seu identificador.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
    responses:
      200:
        description: Chamado encontrado
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora sem conexão
            descricao:
              type: string
              example: A impressora do laboratório não aparece na rede.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: media
            status:
              type: string
              example: aberto
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.put("/chamados/<int:id>")
def atualizar_chamado(id):
    """Atualizar chamado existente
    Atualiza os campos editáveis de um chamado preservando seu identificador original.
    ---
    tags:
      - Chamados
    consumes:
      - application/json
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado a ser atualizado
      - in: body
        name: body
        required: true
        description: Novos dados do chamado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Impressora reconectada com erro de fila
            descricao:
              type: string
              example: A impressora voltou à rede, mas trava ao imprimir arquivos grandes.
            solicitante:
              type: string
              example: Ana
            status:
              type: string
              example: em_andamento
            prioridade:
              type: string
              example: alta
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: Impressora reconectada com erro de fila
            descricao:
              type: string
              example: A impressora voltou à rede, mas trava ao imprimir arquivos grandes.
            solicitante:
              type: string
              example: Ana
            prioridade:
              type: string
              example: alta
            status:
              type: string
              example: em_andamento
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    dados = request.get_json()

    for chamado in chamados:
        if chamado["id"] == id:
            chamado["titulo"] = dados["titulo"]
            chamado["descricao"] = dados["descricao"]
            chamado["solicitante"] = dados["solicitante"]
            chamado["status"] = dados["status"]
            chamado["prioridade"] = dados["prioridade"]
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.delete("/chamados/<int:id>")
def excluir_chamado(id):
    """Excluir chamado por identificador
    Remove permanentemente da memória o chamado correspondente ao identificador informado.
    ---
    tags:
      - Chamados
    produces:
      - application/json
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado a ser removido
    responses:
      204:
        description: Chamado removido com sucesso (sem conteúdo no corpo)
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: Chamado não encontrado
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == id:
            chamados.pop(indice)
            return "", 204

    return jsonify({"mensagem": "Chamado não encontrado"}), 404