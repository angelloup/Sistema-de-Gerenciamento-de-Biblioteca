import streamlit as st
import pandas as pd
import os
from dados import informacoes_livros
st.title("Pagina de acervo")

ARQUIVO_CSV = "livros.csv"

csv_atual = informacoes_livros()

busca = st.text_input("Buscar livro pelo título")

lista_generos = ["Todos"] + list(csv_atual["Genero"].unique()) # declara a opção de ter todos os gêneros e busca na coluna "genero" todos os valores unicos e transforma em lista
genero = st.selectbox("Filtrar por gênero", lista_generos) #agora aparecendo em uma select box para escolher entre "Todos" ou algum gênero que está presente no csv

resultado = csv_atual

if busca:
    resultado = resultado[resultado["Titulo"].str.contains(busca, case=False, na=False)]

if genero != "Todos": #ser for selecionado algum diferente de "Todos" na select box
    resultado = resultado[resultado["Genero"] == genero] #filtra os resultados pelos que aparecem com o mesmo nome na coluna de "genero"

st.write(resultado)
