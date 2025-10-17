import streamlit as st
import dados

st.title("Lista de filmes") 

nome = st.text_input("Nome do fime:")
ano = st.number_input("Ano de Lançamento:", min_value=2010, max_value=2025)
nota = st.slider("Nota do filme:", min_value=0.0, max_value=10.0 )

if st.button('Adicionar'):
    dados.inserir_dados(nome, ano, nota)
    st.success("Filme adicionado a lista com sucesso!")

filmes = dados.obter_dados()
st.header("Lista de Filmes")
st.table(filmes )
