
<div align="center">

<img src="assets/1_ruralinda.png" width="220"/>

# 📚 Sistema de Gerenciamento de Biblioteca

**Uma solução interativa para organização e gerenciamento de acervos bibliotecários.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

![UFRPE](https://img.shields.io/badge/UFRPE-2026-228B22?style=flat-square)
![Interface](https://img.shields.io/badge/Interface-Web%20%7C%20CLI-blue?style=flat-square)
![Persistência](https://img.shields.io/badge/Persistência-CSV%20%7C%20TXT-orange?style=flat-square)

[![Live Demo](https://img.shields.io/badge/Live_Demo-Acessar_Aplicação-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://ruralinda.streamlit.app/)

[Sobre](#-sobre-o-projeto) •
[Funcionalidades](#-funcionalidades) •
[Tecnologias](#-tecnologias-utilizadas) •
[Estrutura](#-estrutura-do-projeto) •
[Instalação](#-como-executar) •
[Autores](#-desenvolvedores)

</div>

---

## 📖 Sobre o projeto

O **Sistema de Gerenciamento de Biblioteca**, também denominado **Biblioteca da Ruralinda**, é uma aplicação desenvolvida em Python com o objetivo de facilitar a organização, consulta e manutenção de acervos bibliotecários.

Desenvolvido inicialmente como uma aplicação de terminal (CLI), o projeto evoluiu para uma interface web interativa utilizando **Streamlit**, incorporando a biblioteca **Pandas** para manipulação e análise dos dados.

A aplicação foi construída colaborativamente durante a disciplina de **Programação I**, do curso de Licenciatura em Computação da Universidade Federal Rural de Pernambuco (UFRPE).

---

## ✨ Funcionalidades

| Funcionalidade | Descrição |
| :--- | :--- |
| 📝 Cadastro | Adiciona novos livros ao acervo |
| 📚 Listagem | Permite consultar os livros cadastrados |
| 🔍 Busca | Localiza livros pelo título na versão CLI |
| ✏️ Edição | Permite atualizar informações dos registros na versão CLI |
| 🗑️ Exclusão | Remove registros do acervo na versão CLI |
| 🔎 Filtragem | Organiza a consulta por gênero ou disponibilidade na versão CLI |
| 📊 Dashboard | Apresenta indicadores quantitativos do acervo |
| 💾 Persistência | Armazena os registros em arquivos locais |
| 🌐 Interface web | Disponibiliza navegação entre páginas utilizando Streamlit |
| 🖥️ Interface CLI | Permite utilizar o sistema diretamente pelo terminal |

---

## 📊 Dashboard do acervo

A interface web apresenta indicadores que permitem acompanhar a situação do acervo bibliotecário.

- Total de livros cadastrados.
- Quantidade de livros disponíveis.
- Quantidade de livros indisponíveis.
- Quantidade de gêneros literários cadastrados.

Os indicadores são calculados a partir dos dados armazenados em CSV, utilizando a biblioteca Pandas.

---

## 🔄 Evolução do projeto

| Característica | Versão CLI | Versão Web |
| :--- | :---: | :---: |
| Linguagem | Python | Python |
| Interface | Terminal | Streamlit |
| Armazenamento | TXT | CSV |
| Manipulação de dados | Listas e dicionários | Pandas DataFrames |
| Navegação | Menu numérico | Múltiplas páginas |
| Estatísticas | Exibição textual | Dashboard de indicadores |

A evolução do projeto permitiu explorar diferentes formas de interação com o usuário, armazenamento de informações e organização de código, preservando a implementação original.

---

## 💻 Tecnologias utilizadas

<div align="center">

<img src="https://skillicons.dev/icons?i=python,git,github" />

<br><br>

<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white"/>
<img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white"/>

</div>

### Conceitos aplicados

- Operações CRUD.
- Estruturas de dados.
- Listas e dicionários.
- Manipulação de arquivos TXT e CSV.
- Manipulação de DataFrames.
- Persistência de dados.
- Funções e modularização de código.
- Interfaces web interativas.
- Análise e visualização de dados.
- Versionamento de código.
- Desenvolvimento colaborativo com branches e pull requests.

---

## 📂 Estrutura do projeto

```text
Sistema-de-Gerenciamento-de-Biblioteca/
│
├── .streamlit/                  # Configurações do Streamlit
├── assets/                      # Recursos visuais
├── pages/                       # Páginas da interface web
│   ├── 1_acervo_e_estatisticas.py
│   ├── 2_cadastrar_livros.py
│   └── 3_edição_de_livro.py
│
├── inicio.py                    # Página inicial da aplicação web
├── dados.py                     # Manipulação e persistência dos dados
├── main.py                      # Aplicação original via terminal
├── Ruralinda.py
├── biblioteca.txt               # Armazenamento da versão CLI
├── livros.csv                   # Armazenamento da versão web
├── .gitignore
└── README.md
```

---

## 🚀 Como executar

### Pré-requisitos

- Python 3
- Pip
- Git (opcional)

### 1. Clone o repositório

```bash
git clone https://github.com/BLeal-dev/Sistema-de-Gerenciamento-de-Biblioteca.git
```

### 2. Acesse o diretório

```bash
cd Sistema-de-Gerenciamento-de-Biblioteca
```

### 3. Instale as dependências

```bash
pip install streamlit pandas
```

### 4. Execute a versão web

```bash
streamlit run inicio.py
```

A aplicação poderá ser acessada pelo navegador, normalmente no endereço:

```text
http://localhost:8501
```

### Executando a versão original (CLI)

Caso prefira utilizar a aplicação diretamente pelo terminal:

```bash
python main.py
```

---

## 💾 Persistência de dados

O projeto utiliza dois formatos de armazenamento local, de acordo com a versão executada.

### Versão web — CSV

Os registros são armazenados no arquivo `livros.csv` e manipulados utilizando Pandas.

| Titulo | Autor | Genero | Ano | Status |
| :--- | :--- | :--- | :--- | :--- |
| O Hobbit | J. R. R. Tolkien | Fantasia | 1937 | Disponível |
| 1984 | George Orwell | Distopia | 1949 | Indisponível |

*Dados ilustrativos.*

### Versão CLI — TXT

Os registros são armazenados no arquivo `biblioteca.txt`, seguindo a estrutura:

```text
titulo;autor;genero;ano;status
```

As duas versões utilizam arquivos de armazenamento independentes.

---

## 🎯 Objetivos acadêmicos

- Consolidar os fundamentos da programação em Python.
- Desenvolver uma solução funcional para um problema real.
- Aplicar conceitos de gerenciamento e persistência de dados.
- Explorar bibliotecas externas do ecossistema Python.
- Desenvolver interfaces gráficas interativas.
- Aprimorar habilidades de organização de código.
- Praticar desenvolvimento colaborativo e controle de versão.

---

## 👥 Desenvolvedores

<div align="center">

<table>
  <tr>
    <td align="center">
      <a href="https://github.com/BLeal-dev">
        <img src="https://github.com/BLeal-dev.png" width="100px;" alt="Bruno Leal"/><br>
        <b>Bruno Leal</b>
      </a>
    </td>
    <td align="center">
      <a href="https://github.com/dns767">
        <img src="https://github.com/dns767.png" width="100px;" alt="Daniel Dantas"/><br>
        <b>Daniel Dantas</b>
      </a>
    </td>
    <td align="center">
      <a href="https://github.com/vasconcelosyan">
        <img src="https://github.com/vasconcelosyan.png" width="100px;" alt="Yan Nário"/><br>
        <b>Yan Nário</b>
      </a>
    </td>
  </tr>
</table>

</div>

---

<div align="center">

### 🎓 Universidade Federal Rural de Pernambuco

**Licenciatura em Computação — Programação I**

Desenvolvido com dedicação, trabalho em equipe e café. ☕

⭐ Se gostou do projeto, considere deixar uma estrela!

</div>
