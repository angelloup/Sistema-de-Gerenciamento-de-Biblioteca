import streamlit as st
import pandas as pd
import os
from dados import informacoes_livros
st.title("Pagina de acervo")

ARQUIVO_CSV = "livros.csv"

csv_atual = informacoes_livros()

busca = st.text_input("Buscar livro pelo título")

if busca:
    resultado = csv_atual[csv_atual["Titulo"].str.contains(busca, case=False, na=False)]
else:
    resultado = csv_atual

st.write(resultado)