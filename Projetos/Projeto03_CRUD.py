from pathlib import Path
import os

import streamlit as st
import pandas as pd 
from datetime import datetime

# streamlit run .\Projetos\Projeto03_CRUD.py


# Tenta usar __file__ (funciona quando executado como script)
pasta_datasets = Path(__file__).parent.parent / 'datasets'


# --- Caminhos dos datasets
caminho_vendas = pasta_datasets / 'vendas.csv'
caminho_filiais = pasta_datasets / 'filiais.csv'
caminho_produtos = pasta_datasets / 'produtos.csv'
        
# --- Leitura dos datasets --- 
df_vendas = pd.read_csv(caminho_vendas, decimal=',', sep=';', index_col=0)
df_filiais = pd.read_csv(caminho_filiais, decimal=',', sep=';', index_col=0)
df_produtos = pd.read_csv(caminho_produtos, decimal=',', sep=';', index_col=0)

df_filiais['cidade/estado'] = df_filiais['cidade'] + '/' + df_filiais['estado']
df_filiais_lista = df_filiais['cidade/estado'].to_list() # Transformando Series em Lista

# --- Adicionando SelectBox para selecionar o dataset --- 
filial_selecionada =st.sidebar.selectbox('Selecione a filial:', df_filiais_lista)

    # >>> Selectbox de Vendedor
lista_vendedores = df_filiais.loc[df_filiais['cidade/estado'] == filial_selecionada, 'vendedores'].iloc[0]
lista_vendedores = lista_vendedores.strip('][').replace("'", '').split(', ')
vendedor_selecionado = st.sidebar.selectbox('Selecione o vendedor:', lista_vendedores)
    # >>> Selectbox de Produto
lista_produtos = df_produtos['nome'].to_list()
produto_selecionado = st.sidebar.selectbox('Selecione o produto:', lista_produtos)
    # >>> Input de texto para nome do Cliente
nome_cliente = st.sidebar.text_input('Nome do cliente')
    # >>> Selectbox de Gênero
genero_selecionado = st.sidebar.selectbox('Gênero do cliente:', ['masculino', 'feminino'])
    # >>> Selectbox de Forma de Pagamento
forma_pag_selecionado = st.sidebar.selectbox('Forma de pagamento:', ['credito', 'pix', 'boleto'])

# Botão de adiciomnar venda
if st.sidebar.button('Adicionar'):
    lista_adicionar = [df_vendas['id_venda'].max() +1, 
                    filial_selecionada.split('/')[0], 
                    vendedor_selecionado, 
                    produto_selecionado, 
                    nome_cliente, 
                    genero_selecionado, 
                    forma_pag_selecionado]
    df_vendas.loc[datetime.now()] = lista_adicionar
    df_vendas.to_csv(pasta_datasets / 'vendas.csv', decimal=',', sep=';')
    st.success('Venda adicionada')

# --- Visualização dos datasets --- 
st.dataframe(df_vendas, height=800, width=1000)

### Visualizar os dataframes
### st.dataframe(df_filiais)
###st.dataframe(df_produtos)



        
        