import streamlit as st
import pandas as pd
import os

ARQUIVO_CSV = "livros.csv" #cria e permite interagir com o livros.csv

# faz com que caso exista algum livro cadastrado, ele seja lido de csv para tabela e caso não tenha,
# cria uma tabela artificial para apenas demonstrar os livros vazios
def informacoes_livros():
    if os.path.exists(ARQUIVO_CSV):
        return pd.read_csv(ARQUIVO_CSV)
    else:
        colunas = ["Título", "Autor", "Genero", "Ano", "Status"]
        tabela_vazia = pd.DataFrame(columns=colunas)
        tabela_vazia.to_csv(ARQUIVO_CSV, index=False)
        return tabela_vazia
# serve para cadastrar novos livros
def fim_cadastro():
    st.title("Cadastrar Livros")
    st.subheader("IMPORTANTE!!! Os dados devem ser preenchidos com a escrita correta (de acordo com a norma padrão), se não o programa não funcionará corretamente")
    titulo = st.text_input("Digite o titulo do livro: ")
    autor = st.text_input("Digite o autor do livro: ")
    genero = st.text_input("Digite o genero do livro: ")
    ano = st.number_input("Digite o ano do livro: ", max_value=2026, step=1)
    status = st.selectbox("Status do livro", ["Disponível", "Indisponível"])
    dados_novos = { #dicionário que armazena os valores do novo livro
        "Titulo": titulo,
        "Autor": autor,
        "Genero": genero,
        "Ano": ano,
        "Status": status
    }
    if st.button("Cadastrar"):
        # serve para verificar se há algum espaço em branco
        if not titulo or not autor or not genero:
            st.error("Há espaços ainda não preenchidos!")
        # aqui ele atualiza o csv com o novo livro cadastrado
        else:
            csv_atual = pd.read_csv("livros.csv") #lê o csv em formato de tabela
            csv_novo = pd.DataFrame([dados_novos]) #transforma em dataframe o dicionário novo
            csv_atual = pd.concat([csv_atual, csv_novo], ignore_index=True) #concatena o csv atual com os novos valores e atualiza o csv atual
            csv_atual.to_csv("livros.csv", index=False) #volta a formato de csv
            st.success("Livro cadastrado com sucesso!")
            return csv_atual

#serve para gravar novos valores/atualizar o csv, ao transformar ele em texto para conseguir atualizar
def gravar_csv(tabela):
    tabela.to_csv(ARQUIVO_CSV, index=False)