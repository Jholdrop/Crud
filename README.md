# CRUD em JSON com Python

Projeto simples para praticar operações de CRUD (Create, Read, Update, Delete) utilizando um arquivo JSON como base de dados, sem uso de banco de dados ou frameworks.

## Funcionalidades

Cadastrar pessoas em um grupo (alunos ou professores)
Listar todos os registros
Listar registros por grupo
Atualizar uma pessoa pelo ID
Deletar uma pessoa pelo ID

## Estrutura dos dados

O arquivo `dados.json` é organizado da seguinte forma:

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

Python
Módulos `json` e `os`

## Como executar

Execute o arquivo Python no terminal:

```
python crud.py ou
rode com a opção RUN do VSCODE
```

## Observações

Os dados são salvos no arquivo JSON
O sistema roda no terminal
O ID é gerado automaticamente

## Arquivos

`crud.py`
`dados.json`
