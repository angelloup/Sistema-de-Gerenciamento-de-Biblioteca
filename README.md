
<div align="center">

# 📚 Sistema de Gerenciamento de Biblioteca

**Gerenciamento de acervo bibliotecário com Python**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)
![UFRPE](https://img.shields.io/badge/UFRPE-2026-228B22?style=for-the-badge)

[Sobre](#-sobre-o-projeto) •
[Funcionalidades](#-funcionalidades) •
[Tecnologias](#-tecnologias-utilizadas) •
[Instalação](#-como-executar) •
[Autores](#-desenvolvedores)

</div>

---

## 📖 Sobre o projeto

O **Sistema de Gerenciamento de Biblioteca** é uma aplicação desenvolvida em Python com o objetivo de facilitar a organização e manutenção de acervos bibliotecários.

O sistema disponibiliza uma interface interativa via terminal (CLI), permitindo realizar operações CRUD, consultas, filtragens e geração de estatísticas, utilizando arquivos locais para garantir a persistência dos dados.

O projeto foi desenvolvido durante a disciplina de **Programação I**, na Universidade Federal Rural de Pernambuco (UFRPE).

---

## ✨ Funcionalidades

| Funcionalidade | Descrição |
| :--- | :--- |
| 📝 Cadastro | Adiciona novos livros ao acervo |
| 📚 Listagem | Exibe todos os livros cadastrados |
| 🔍 Busca | Localiza livros pelo título |
| ✏️ Atualização | Modifica informações de um livro |
| 🗑️ Exclusão | Remove livros do acervo |
| 🔎 Filtragem | Filtra por gênero ou disponibilidade |
| 📊 Estatísticas | Apresenta informações sobre o acervo |
| 💾 Persistência | Armazena os dados em arquivo TXT |

---

## 💻 Tecnologias utilizadas

<div align="center">

<img src="https://skillicons.dev/icons?i=python,git,github" />

</div>

### Conceitos aplicados

- Operações CRUD
- Manipulação de arquivos
- Listas e dicionários
- Funções e organização de código
- Estruturas condicionais e de repetição
- Persistência de dados
- Interface de linha de comando (CLI)
- Versionamento de código
- Desenvolvimento colaborativo

---

## 🖥️ Interface do sistema

```text
--------------------------------------------------
              BIBLIOTECA DA RURALINDA
--------------------------------------------------
1. Cadastrar um livro
2. Listar todos os livros
3. Alterar um livro
4. Excluir um livro
5. Filtrar livros
6. Buscar um livro
7. Estatísticas do acervo
0. Sair
--------------------------------------------------
```

---

## 🚀 Como executar

### Pré-requisitos

- Python 3
- Git (opcional)

### 1. Clone o repositório

```bash
git clone https://github.com/BLeal-dev/Sistema-de-Gerenciamento-de-Biblioteca.git
```

### 2. Acesse o diretório

```bash
cd Sistema-de-Gerenciamento-de-Biblioteca
```

### 3. Execute a aplicação

```bash
python main.py
```

O sistema não necessita de bibliotecas externas.
O arquivo de armazenamento é criado automaticamente ao cadastrar o primeiro livro.

---

## 💾 Persistência de dados

Os registros são armazenados localmente no arquivo `biblioteca.txt`, permitindo que as informações sejam recuperadas mesmo após o encerramento da aplicação.

Cada registro possui a seguinte estrutura:

```text
titulo;autor;genero;ano;status
```

---

## 🎯 Objetivos acadêmicos

- Consolidar os fundamentos da programação em Python.
- Desenvolver uma aplicação funcional para um problema real.
- Trabalhar com armazenamento e recuperação de dados.
- Aplicar boas práticas de organização de código.
- Desenvolver habilidades de trabalho em equipe.
- Utilizar branches, commits e pull requests no GitHub.

---

## 👥 Desenvolvedores

| Desenvolvedor |
| :--- |
| [Bruno Leal](https://github.com/BLeal-dev) |
| Daniel Dantas |
| Yan Nário |

---

<div align="center">

### 🎓 Universidade Federal Rural de Pernambuco

**Licenciatura em Computação — Programação I**

Desenvolvido com dedicação e café. ☕

⭐ Se gostou do projeto, considere deixar uma estrela!

</div>
