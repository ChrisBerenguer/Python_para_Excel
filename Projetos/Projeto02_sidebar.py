from pathlib import Path

import streamlit as st
import pandas as pd 

# streamlit run .\Projetos\Projeto02_sidebar.py



pasta_datasets = Path(__file__).parent.parent / 'datasets'

df_vendas = pd.read_csv(pasta_datasets / 'vendas.csv', decimal=',', sep=';', index_col=0)



# Colocar sidebar para filtros 

colunas = list(df_vendas.columns) # Pegar todas as colunas do dataframe

colunas_select = st.sidebar.multiselect('Selecione as colunas:', colunas, colunas) # Colunas selecionadas no sidebar, valores default são todas as colunas

# adicionando sidebar com filtros para as colunas selecionadas
col1, col2 = st.sidebar.columns(2)
col_filtro =col1.selectbox('Coluna:', [c for c in colunas if c not in ['id_venda']])
valor_filtro = col2.selectbox('Valor:', list(df_vendas[col_filtro].unique()))

status_filtrar = col1.button('🔍Filtrar')
status_limpar = col2.button('🧹Limpar')

if status_filtrar:
    st.dataframe(df_vendas.loc[df_vendas[col_filtro] == valor_filtro, colunas_select])
elif status_limpar:
    st.dataframe(df_vendas[colunas_select], height=800)
else:
    st.dataframe(df_vendas[colunas_select], height=800)


st.dataframe(df_vendas[colunas_select])