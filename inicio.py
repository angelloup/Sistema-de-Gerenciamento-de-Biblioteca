import streamlit as st

from dados import informacoes_livros

csv_atual = informacoes_livros()

status = csv_atual["Status"].fillna("") #fillna("") previne que o código quebre se apagarem todos os livros

total_livros = len(csv_atual)
disponiveis = (status == "Disponível").sum()
indisponiveis = (status == "Indisponível").sum()
total_generos = csv_atual["Genero"].nunique()
st.image("assets/1_ruralinda.png")

st.title("Acervo de Livros")

livros_cads_colum, dipo_colum, indi_colum, gen_colum = st.columns(4)

livros_cads_colum.metric("Livros cadastrados", total_livros)
dipo_colum.metric("Disponíveis", disponiveis)
indi_colum.metric("Indisponíveis", indisponiveis)
gen_colum.metric("Gêneros", total_generos)

