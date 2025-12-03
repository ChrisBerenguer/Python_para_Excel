from pathlib import Path
import pandas as pd 
from datetime import date, datetime, timedelta
import streamlit as st


COMISSAO = 0.08

# streamlit run .\Projetos\Projeto04_view_vendas.py

pasta_datasets = Path(__file__).parent.parent / 'datasets'
df_vendas = pd.read_csv('datasets/vendas.csv', decimal=',', sep=';', index_col=0, parse_dates=True) # parse_dates=True para converter a coluna data para datetime
df_filiais = pd.read_csv('datasets/filiais.csv', decimal=',', sep=';', index_col=0)
df_produtos = pd.read_csv('datasets/produtos.csv', decimal=',', sep=';', index_col=0)

# PAsso 1: Dar um merge entre os dataframes df_vendas e df_produtos para adicionar o preco dos produtos nas vendas
df_produtos = df_produtos.rename(columns={'nome': 'produto'})
df_vendas = df_vendas.reset_index() # Retirar o índice 
df_vendas = pd.merge(left=df_vendas, # DataFrame a ser mesclado
                     right=df_produtos[['preco', 'produto']],
                     on='produto',
                     how='left')

df_vendas = df_vendas.set_index('data') # Re-adicionar o índice data

df_vendas['comissao'] = df_vendas['preco'] * COMISSAO # Calcular a comissão das vendas 



# Passo 2: Criar o sidebar para selecionar a data inicial e final

data_default = df_vendas.index.date.max() # Data default é a data mais recente
data_inicio = st.sidebar.date_input('Data Inicial', df_vendas.index.date.max() - timedelta(days=6))
data_final = st.sidebar.date_input('Data Final', df_vendas.index.date.max())

# Passo 3: Cortar o dataframe df_vendas para as datas selecionadas
df_vendas_cortado = df_vendas[(df_vendas.index.date >= data_inicio) & (df_vendas.index.date < data_final + timedelta(days=1))] # O + timedelta(days=1) é para incluir a data final

# Passo 4: Criar o dashboard de números gerais
st.markdown('# Números Gerais') 
col11, col12 = st.columns(2)

valor_vendas = df_vendas_cortado['preco'].sum()
valor_vendas = f"R$ {valor_vendas:.2f}"
col11.metric('Valor de vendas no período', valor_vendas)
col12.metric('Quantidade de vendas no período', df_vendas_cortado['preco'].count())

st.divider() # Adicionar uma linha divisória

# Passo 5: Criar o dashboard de números gerais por filial
principal_filial = df_vendas_cortado['filial'].value_counts().index[0]
st.markdown(f'# Principal Filial: {principal_filial}')  # Pega a filial que mais vendeu
col21, col22 = st.columns(2) 
valor_vendas = df_vendas_cortado[df_vendas_cortado['filial'] == principal_filial]['preco'].sum()
valor_vendas = f"R$ {valor_vendas:.2f}"
quantidade_vendas = df_vendas_cortado[df_vendas_cortado['filial'] == principal_filial]['preco'].count()
col21.metric('Valor de vendas no período', valor_vendas)
col22.metric('Quantidade de vendas no período', quantidade_vendas)

st.divider() # Adicionar uma linha divisória

# Passo 6: Criar o dashboard de números gerais por vendedor 
principal_vendedor = df_vendas_cortado['vendedor'].value_counts().index[0]
st.markdown(f'# Principal Vendedor: {principal_vendedor}')
valor_vendas = df_vendas_cortado[df_vendas_cortado['vendedor'] == principal_vendedor]['preco'].sum()
valor_vendas = f"R$ {valor_vendas:.2f}"
valor_comissao = df_vendas_cortado[df_vendas_cortado['vendedor'] == principal_vendedor]['comissao'].sum()
valor_comissao = f"R$ {valor_comissao:.2f}"

col31, col32 = st.columns(2)
col31.metric('Valor de vendas no período', valor_vendas)
col32.metric('Comissão de vendas no período', valor_comissao)

