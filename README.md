# Resumo dos Estudos

Este repositório contém exercícios e projetos estudados em Python. Abaixo está o resumo do que foi estudado em cada pasta e arquivo principal.

## Aulas-Alura

### exercicios-listas
- `alunos.py`: leitura de dados via `input`, processamento de listas e conversão de tipos (`str`, `int`, `float`).
- `notas.py`: manipulação de listas numéricas e ordenação com `sort()`.
- `despensa.py`: verificação de existência de itens em uma lista e uso de `if`/`else`.
- `voluntarios.py`: interação com o usuário em loop `while`, cadastro de nomes e controle de saída.

### Projeto-teste-POO
- `modelos/avaliacao.py`: classe `Avaliacao` com construtor e atributos privados.
- `modelos/restaurante.py`: classes para modelar restaurante e suas avaliações.
- `modelos/cardapio/`: definição de itens de cardápio (`prato.py`, `bebida.py`, `item_cardapio.py`) e composição de objetos.
- `app.py`: aplicação que usa os modelos para criar instâncias e demonstrar programação orientada a objetos.

### Sabor-Express
- `app.py`: consumo de uma API pública de restaurantes com `requests`, tratamento de JSON e organização de dados por restaurante.
- `main.py`: criação de uma API simples com FastAPI, endpoints de teste e busca de cardápios por restaurante.
- arquivos JSON dos restaurantes: exemplos de saída escrita em arquivos locais.

## Aulas-Flask
- `app/__init__.py`: configuração de Flask, SQLAlchemy, Flask-Migrate e Flask-Login.
- `app/controllers/default.py`: rotas para `index`, `login`, listagem de usuários, atualização e exclusão de usuários.
- `app/models/forms.py`: formulário de login com `FlaskForm`, `StringField`, `PasswordField`, `BooleanField` e validação.
- `app/models/tables.py`: modelos de banco de dados com SQLAlchemy para `User`, `Post` e `Follow`, incluindo relacionamento entre tabelas.
- `templates/`: páginas HTML de base, login e listagem de usuários para renderização do Flask.
- `requirements.txt`: dependências do projeto Flask.

## Cripto
- `Conjunto1/`: exercícios iniciais de criptografia e codificação em Python.
  - `ex1.py`: conversão de hex para bytes e codificação em Base64.
  - outros arquivos (`ex2.py` até `ex8.py`): práticas variadas com técnicas de criptografia e manipulação de dados.
- `Conjunto2/`: exercícios de conceitos mais avançados, incluindo padding e formatação de dados.
  - `ex9.py`: implementação de padding PKCS#7 para blocos de dados.
  - outros arquivos (`ex10.py` até `ex16.py`): continuidade dos estudos em criptografia e segurança.

## exemplos-aulas
- `aula1.py` até `aula18.py`: exemplos de aulas de Python, cobrindo conceitos básicos como tipos de dados, estruturas de controle, funções, listas, dicionários e manipulação de arquivos.
- `empregados.txt`: arquivo de dados usado em exemplos de leitura e processamento de texto.

## Observações gerais
- O repositório também contém um `.gitignore` para ignorar ambientes virtuais, arquivos de cache Python e outros arquivos gerados automaticamente.
- O branch principal do repositório foi renomeado para `main` e configurado para rastrear `origin/main`.
