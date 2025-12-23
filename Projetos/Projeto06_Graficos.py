from pathlib import Path
from datetime import date, timedelta

import streamlit as st 
import pandas as pd 
import plotly.express as px
px.defaults.template = "plotly_dark"

# streamlit run .\Projetos\Projeto06_Graficos.py
PERCENTUAL_COMISSAO = 0.08
COLUNAS_ANALISE = ['filial', 'vendedor', 'produto'] 

st.set_page_config(layout="wide") # Configurando o layout da página para wide

# --- Leitura dos datasets --- 
pasta_datasets = Path(__file__).parent.parent / 'datasets'
df_vendas = pd.read_csv(pasta_datasets / 'vendas.csv', decimal=',', sep=';', index_col=0, parse_dates=True)
df_filiais = pd.read_csv(pasta_datasets / 'filiais.csv', decimal=',', sep=';', index_col=0)
df_produtos = pd.read_csv(pasta_datasets / 'produtos.csv', decimal=',', sep=';', index_col=0)


# --- Renomeando as colunas --- 
df_produtos = df_produtos.rename(columns={'nome': 'produto'}) # Renomeando a coluna 'nome' para 'produto'
df_vendas = pd.merge(df_vendas.reset_index(), df_produtos[['produto', 'preco']], on='produto').set_index('data') # Mesclando os datasets df_vendas e df_produtos
df_vendas['comissao'] = df_vendas['preco'] * PERCENTUAL_COMISSAO # Calculando a comissão das vendas


# --- Criando o side bar para selecionar as datas --- 
data_inicio = st.sidebar.date_input('Data Inicial', 
                                    value=df_vendas.index.date.max() - timedelta(days=7),
                                    format='DD/MM/YYYY') # Data inicial default é a data mais recente - 7 dias
data_final = st.sidebar.date_input('Data Final',
                                    value=df_vendas.index.date.max(),
                                    format='DD/MM/YYYY') # Data final default é a data mais recente


# --- Cortando o filtro do dataframe df_vendas para as datas selecionadas --- 
df_vendas_corte = df_vendas[(df_vendas.index.date >= data_inicio) & (df_vendas.index.date < data_final + timedelta(days=1))]
valor_vendas = f"R$ {df_vendas_corte['preco'].sum():.2f}" # Formata o valor das vendas para 2 casas decimais
qt_vendas = df_vendas_corte['preco'].count() # Conta o número de vendas

# --- Criando a imagem dos Big Numbers --- 
col11, col12, col13 = st.columns([0.5, 0.25, 0.25])  # Cria 3 colunas com largura igual
col11.markdown('# Números Gerais')
col12.metric('Valor de vendas no período', valor_vendas)
col13.metric('Quantidade de vendas no período', qt_vendas)

st.divider()


# --- Criando 2 colunas para os gráficos de linha e para o gráfico de pizza --- 

col21, col22 = st.columns(2)

df_vendas_corte['dia_venda'] = df_vendas_corte.index.date
vendas_dia = df_vendas_corte.groupby('dia_venda').agg({'preco': 'sum'})
fig = px.line(vendas_dia)
col21.plotly_chart(fig)

analise_sel = st.sidebar.selectbox('Analisar:', 
                                   COLUNAS_ANALISE) # Seleciona a coluna de análise

fig = px.pie(df_vendas, values='preco', names=analise_sel)
col22.plotly_chart(fig)

st.divider()
# st.dataframe(df_vendas_corte)