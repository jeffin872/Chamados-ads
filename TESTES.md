# Registro de Testes Manuais do CRUD (Swagger UI)

Testes executados pela interface Swagger UI (`/apidocs/`) com o servidor recém-iniciado, sem reinicializações durante a sequência.

## Passo 1 — Listar sem registros
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` e array vazio `[]`.
- **Status e resultado observados:** HTTP `200`, corpo `[]`.
- **Situação:** Sucesso.

## Passo 2 — Cadastrar dois chamados diferentes
- **Operação executada:** `POST /chamados` (duas requisições)
- **JSON enviado (1º chamado):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
- **JSON enviado (2º chamado):**
```json
{
  "titulo": "Wi-Fi lento",
  "descricao": "Queda constante de conexão na sala 3.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
- **Resultado esperado:** HTTP `201` em ambos, com IDs distintos e status inicial `"aberto"`.
- **Status e resultado observados:**
  - 1ª requisição: HTTP `201`, retornado chamado com `id: 1` e `status: "aberto"`.
  - 2ª requisição: HTTP `201`, retornado chamado com `id: 2` e `status: "aberto"`.
- **Situação:** Sucesso.

## Passo 3 — Listar os chamados
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` com os dois registros cadastrados no array.
- **Status e resultado observados:** HTTP `200`, array contendo os chamados de `id: 1` e `id: 2`.
- **Situação:** Sucesso.

## Passo 4 — Consultar cada chamado pelo ID
- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** HTTP `200` e os dados correspondentes a cada ID.
- **Status e resultado observados:**
  - `GET /chamados/1`: HTTP `200`, dados do chamado da Ana (`id: 1`).
  - `GET /chamados/2`: HTTP `200`, dados do chamado do Carlos (`id: 2`).
- **Situação:** Sucesso.

## Passo 5 — Atualizar o primeiro chamado
- **Operação executada:** `PUT /chamados/1`
- **JSON enviado:**
```json
{
  "titulo": "Impressora reconectada com erro de fila",
  "descricao": "A impressora voltou à rede, mas trava ao imprimir arquivos grandes.",
  "solicitante": "Ana",
  "status": "em_andamento",
  "prioridade": "alta"
}
```
- **Resultado esperado:** HTTP `200`, mesmo ID (`1`) e campos atualizados.
- **Status e resultado observados:** HTTP `200`, retornado objeto mantendo `id: 1` com `titulo`, `descricao`, `status: "em_andamento"` e `prioridade: "alta"` atualizados.
- **Situação:** Sucesso.

## Passo 6 — Consultar os dois chamados novamente
- **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
- **Resultado esperado:** Primeiro chamado atualizado e segundo preservado sem alterações.
- **Status e resultado observados:**
  - `GET /chamados/1`: HTTP `200`, retornou os novos valores atualizados no Passo 5.
  - `GET /chamados/2`: HTTP `200`, manteve intactos os dados originais (`status: "aberto"`, `titulo: "Wi-Fi lento"`).
- **Situação:** Sucesso.

## Passo 7 — Excluir o primeiro chamado
- **Operação executada:** `DELETE /chamados/1`
- **Resultado esperado:** HTTP `204`, sem corpo na resposta.
- **Status e resultado observados:** HTTP `204`, resposta vazia (sem corpo).
- **Situação:** Sucesso.

## Passo 8 — Consultar o chamado excluído
- **Operação executada:** `GET /chamados/1`
- **Resultado esperado:** HTTP `404` e mensagem JSON informando que não foi encontrado.
- **Status e resultado observados:** HTTP `404`, corpo `{"mensagem": "Chamado não encontrado"}`.
- **Situação:** Sucesso.

## Passo 9 — Listar novamente
- **Operação executada:** `GET /chamados`
- **Resultado esperado:** HTTP `200` contendo apenas o segundo chamado.
- **Status e resultado observados:** HTTP `200`, array contendo apenas o chamado de `id: 2`.
- **Situação:** Sucesso.

## Passo 10 — Atualizar e excluir um ID inexistente
- **Operação executada:** `PUT /chamados/99` e `DELETE /chamados/99` (seguido de `GET /chamados` para conferência)
- **JSON enviado no `PUT /chamados/99`:**
```json
{
  "titulo": "Teste inexistente",
  "descricao": "Tentativa de atualização de registro inexistente.",
  "solicitante": "Ana",
  "status": "fechado",
  "prioridade": "baixa"
}
```
- **Resultado esperado:** HTTP `404` em ambas as operações, sem alterar os registros existentes.
- **Status e resultado observados:**
  - `PUT /chamados/99`: HTTP `404`, corpo `{"mensagem": "Chamado não encontrado"}`.
  - `DELETE /chamados/99`: HTTP `404`, corpo `{"mensagem": "Chamado não encontrado"}`.
  - Conferência via `GET /chamados`: registro `id: 2` permaneceu inalterado.
- **Situação:** Sucesso.