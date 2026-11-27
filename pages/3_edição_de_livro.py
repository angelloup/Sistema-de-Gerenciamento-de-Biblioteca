import streamlit as st
import pandas as pd
from dados import fim_cadastro, informacoes_livros, gravar_csv

csv_atual = informacoes_livros()

st.title("Edição de livros")

if csv_atual.empty:
    st.info("Nenhum livro cadastrado ainda.")
else:
    acao = st.radio("O que deseja fazer?", ["Alterar livro", "Excluir livro"])
    if acao == "Alterar livro":
        lista_titulos = list(csv_atual["Titulo"])
        titulo = st.selectbox("Escolha o livro que deseja alterar", lista_titulos)

        posicao = lista_titulos.index(titulo)  # recebe a str da selectbox e acha a posição referente no csv
        # devolvendo o index desse titulo no csv

    # Lembrar que framework se assemelha a matriz [i = index, j= coluna com nome], mas caso não use .loc se lê ao contrário
        titulo_atual = csv_atual.loc[posicao, "Titulo"] #coloquei o .loc por que permite organizar no formato de matriz normal
        autor_atual = csv_atual.loc[posicao, "Autor"]# caso não tivesse colocado o .loc teria que escrever invertido na notação de matriz
        genero_atual = csv_atual.loc[posicao, "Genero"]# csv_atual["Genero"][posicao]
        ano_atual = int(csv_atual.loc[posicao, "Ano"])

        novo_titulo = st.text_input("Título", value=titulo_atual)
        novo_autor = st.text_input("Autor", value=autor_atual)
        novo_genero = st.text_input("Gênero", value=genero_atual)
        novo_ano = st.number_input("Ano", max_value=2026, value=ano_atual, step=1)

        #atualiza o csv com a mesma lógica que a de cima, só que invertendo para agora o csv_atual receber as novas variáveis que é o livro editado
        if st.button("Salvar alterações"):
            csv_atual.loc[posicao, "Titulo"] = novo_titulo
            csv_atual.loc[posicao, "Autor"] = novo_autor
            csv_atual.loc[posicao, "Genero"] = novo_genero
            csv_atual.loc[posicao, "Ano"] = novo_ano
            gravar_csv(csv_atual)
            st.success("Livro alterado com sucesso!")
    elif acao == "Excluir livro":
        lista_titulos2 = list(csv_atual["Titulo"])
        titulo2 = st.selectbox("Escolha o livro que deseja apagar", lista_titulos2)

        posicao2 = lista_titulos2.index(titulo2)
        if st.button("Excluir livro"):
            csv_atual = csv_atual.drop(posicao2)
            gravar_csv(csv_atual)