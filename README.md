# CRUD em JSON com Node.js

Projeto simples para praticar operações de CRUD (Create, Read, Update, Delete) usando um arquivo JSON como base de dados, sem banco e sem frameworks.

## Funcionalidades

Cadastrar pessoas em um grupo (alunos ou professores)
Listar todos os registros
Listar registros por grupo
Atualizar uma pessoa pelo ID
Deletar uma pessoa pelo ID

## Estrutura dos dados

O arquivo `dados.json` é organizado assim:

```json
{
  "alunos": [],
  "professores": []
}
```

Cada registro possui:

```json
{
  "id": 1,
  "nome": "João",
  "idade": 20
}
```

## Tecnologias

Node.js
Módulo `fs`
prompt-sync

## Como executar

Instale a dependência:
npm install prompt-sync

Execute o projeto:
node app.js

## Observações

Os dados são salvos no arquivo JSON
O sistema roda no terminal
O ID é gerado automaticamente

## Arquivos

`app.js`
`dados.json`
