import streamlit as st
import pandas as pd
import os

ARQUIVO_CSV = "livros.csv" #cria e permite interagir com o livros.csv

def informacoes_livros():
    if os.path.exists(ARQUIVO_CSV):
        return pd.read_csv(ARQUIVO_CSV)
    else:
        colunas = ["Título", "Autor", "Genero", "Ano", "Status"]
        tabela_vazia = pd.DataFrame(columns=colunas)
        tabela_vazia.to_csv(ARQUIVO_CSV, index=False)
        return tabela_vazia

def fim_cadastro():
    st.title("Cadastrar Livros")
    st.subheader("IMPORTANTE!!! Os dados devem ser preenchidos com a escrita correta (de acordo com a norma padrão), se não o programa não funcionará corretamente")
    titulo = st.text_input("Digite o titulo do livro: ")
    autor = st.text_input("Digite o autor do livro: ")
    genero = st.text_input("Digite o genero do livro: ")
    ano = st.number_input("Digite o ano do livro: ", max_value=2026, step=1)
    status = st.selectbox("Status do livro", ["Disponível", "Indisponível"])
    dados_novos = {
        "Titulo": titulo,
        "Autor": autor,
        "Genero": genero,
        "Ano": ano,
        "Status": status
    }
    if st.button("Cadastrar"):
        if not titulo or not autor or not genero:
            st.error("Há espaços ainda não preenchidos!")
        else:
            csv_atual = pd.read_csv("livros.csv")
            csv_novo = pd.DataFrame([dados_novos])
            csv_atual = pd.concat([csv_atual, csv_novo], ignore_index=True)
            csv_atual.to_csv("livros.csv", index=False)
            return csv_atual

def gravar_csv(tabela):
    tabela.to_csv(ARQUIVO_CSV, index=False)