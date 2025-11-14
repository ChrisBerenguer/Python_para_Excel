from pathlib import Path
import pandas as pd

import streamlit as st 


pasta_atual = Path(__file__).parent.parent / 'datasets'
caminho_vendas = pasta_atual / 'vendas.csv'


df_vendas = pd.read_csv(caminho_vendas, sep=';', decimal=',')

st.dataframe(df_vendas)