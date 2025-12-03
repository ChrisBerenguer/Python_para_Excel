# Python para Usuários de Excel

Curso da Asimov Academy focado em ensinar Python para usuários que já trabalham com Excel, utilizando bibliotecas como pandas, matplotlib e plotly para manipulação e visualização de dados.

## 📋 Descrição

Este repositório contém materiais de aprendizado e projetos práticos que demonstram como usar Python para realizar tarefas comuns do Excel, incluindo:

- Manipulação de dados com pandas
- Visualização de dados com matplotlib e plotly
- Criação de aplicações web interativas com Streamlit
- Trabalho com arquivos CSV e Excel

## 🚀 Instalação

### Pré-requisitos

- Python 3.10 ou superior
- pip (gerenciador de pacotes Python)

### Passos para instalação

1. Clone ou baixe este repositório

2. Crie um ambiente virtual (recomendado):
```bash
python -m venv venv
```

3. Ative o ambiente virtual:
   - **Windows (PowerShell):**
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```
   - **Windows (CMD):**
     ```cmd
     venv\Scripts\activate.bat
     ```
   - **Linux/Mac:**
     ```bash
     source venv/bin/activate
     ```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 📦 Dependências

As principais dependências do projeto são:

- `pandas` - Manipulação e análise de dados
- `openpyxl` - Leitura e escrita de arquivos Excel
- `matplotlib` - Visualização de dados
- `plotly` - Gráficos interativos
- `streamlit` - Criação de aplicações web
- `ipykernel` - Suporte para Jupyter Notebooks

## 📁 Estrutura do Projeto

```
Python_para_Excel/
├── Aula01.ipynb
├── Aula02.ipynb
├── Aula03.ipynb
├── Aula4.ipynb
├── Aula5_Colunas.ipynb
├── Aula6_Linhas.ipynb
├── Aula07_PROCV.ipynb
├── Aula08_Calculos.ipynb
├── Aula09_Pivotando_Tabelas.ipynb
├── Projetos/
│   ├── Projeto01_tabela.py
│   ├── Projeto02_sidebar.py
│   ├── Projeto03_CRUD.py
│   ├── Projeto04_view_vendas.py
│   └── Projeto05_Tabela_Dinamica.py
├── datasets/
│   ├── vendas.csv
│   ├── vendas.xlsx
│   ├── produtos.csv
│   ├── produtos.xlsx
│   ├── filiais.csv
│   ├── filiais.xlsx
│   └── gerador_de_vendas.py
├── requirements.txt
└── README.md
```

## 🎯 Como Executar os Projetos

### Projeto 01 - Visualização de Tabela

Aplicação Streamlit simples que exibe uma tabela de vendas:

```bash
streamlit run .\Projetos\Projeto01_tabela.py
```

### Projeto 02 - Tabela com Sidebar e Filtros

Aplicação Streamlit com sidebar para seleção de colunas e filtros:

```bash
streamlit run .\Projetos\Projeto02_sidebar.py
```

### Projeto 03 - CRUD (Create, Read, Update, Delete)

Aplicação Streamlit para adicionar novas vendas ao dataset:

```bash
streamlit run .\Projetos\Projeto03_CRUD.py
```

### Projeto 04 - Dashboard de Vendas

Aplicação Streamlit com dashboard interativo de análise de vendas:

```bash
streamlit run .\Projetos\Projeto04_view_vendas.py
```

### Projeto 05 - Tabela Dinâmica

Aplicação Streamlit para criar tabelas dinâmicas interativas:

```bash
streamlit run .\Projetos\Projeto05_Tabela_Dinamica.py
```

## 📖 Conceitos de Pandas e Streamlit Utilizados

### 🐼 **Conceitos de Pandas**

#### **Leitura e Manipulação de Dados**
- `pd.read_csv()` - Leitura de arquivos CSV com parâmetros customizados (`sep`, `decimal`, `index_col`, `parse_dates`)
- `pd.merge()` - Mesclagem de DataFrames (equivalente ao PROCV do Excel)
- `df.rename()` - Renomeação de colunas
- `df.reset_index()` / `df.set_index()` - Manipulação de índices
- `df.to_csv()` - Exportação de DataFrames para CSV

#### **Seleção e Filtragem de Dados**
- `df.loc[]` - Seleção por rótulos (linhas e colunas)
- `df.iloc[]` - Seleção por posição inteira
- Filtros booleanos com operadores `&`, `|`
- Seleção de colunas específicas: `df[['col1', 'col2']]`
- Filtros condicionais: `df[df['coluna'] == valor]`

#### **Transformação de Dados**
- Criação de novas colunas: `df['nova_coluna'] = ...`
- Operações matemáticas entre colunas
- `df.columns` - Acesso às colunas do DataFrame
- `df.to_list()` - Conversão de Series para lista
- Manipulação de strings: `.split()`, `.strip()`, `.replace()`

#### **Agregação e Análise**
- `df.groupby()` - Agrupamento de dados
- `df.agg()` - Aplicação de múltiplas funções de agregação
- `df.pivot_table()` - Criação de tabelas dinâmicas
- Funções de agregação: `.sum()`, `.count()`, `.max()`, `.min()`, `.mean()`
- `df.value_counts()` - Contagem de valores únicos

#### **Manipulação de Datas**
- `parse_dates=True` - Conversão automática de strings para datetime
- `df.index.date` - Extração de datas do índice
- Filtros por intervalo de datas usando `timedelta`

### 🎨 **Conceitos de Streamlit**

#### **Componentes de Interface**
- `st.dataframe()` - Exibição de DataFrames em formato de tabela interativa
- `st.sidebar` - Criação de barra lateral para controles
- `st.columns()` - Criação de layouts em colunas
- `st.markdown()` - Renderização de texto em Markdown
- `st.divider()` - Linha divisória visual

#### **Widgets de Entrada (Sidebar)**
- `st.sidebar.selectbox()` - Menu suspenso para seleção única
- `st.sidebar.multiselect()` - Seleção múltipla de opções
- `st.sidebar.text_input()` - Campo de texto para entrada
- `st.sidebar.date_input()` - Seletor de data
- `st.sidebar.button()` - Botão interativo

#### **Exibição de Métricas e Dados**
- `st.metric()` - Exibição de métricas com valores formatados
- `st.success()` - Mensagem de sucesso
- `st.error()` - Mensagem de erro
- `st.info()` - Mensagem informativa

### 📊 **Conceitos Aplicados por Projeto**

#### **Projeto 01 - Visualização de Tabela**
- ✅ Leitura de CSV com pandas
- ✅ Exibição básica com `st.dataframe()`

#### **Projeto 02 - Tabela com Sidebar e Filtros**
- ✅ `st.sidebar.multiselect()` - Seleção de colunas
- ✅ `st.sidebar.selectbox()` - Filtros dinâmicos
- ✅ `st.sidebar.columns()` - Layout em colunas
- ✅ `st.sidebar.button()` - Ações de filtrar/limpar
- ✅ Filtros condicionais com pandas (`df.loc[]`)
- ✅ Seleção dinâmica de colunas

#### **Projeto 03 - CRUD**
- ✅ `st.sidebar.selectbox()` - Seleção de filial, vendedor, produto
- ✅ `st.sidebar.text_input()` - Entrada de nome do cliente
- ✅ Manipulação de listas e strings
- ✅ Adição de novas linhas: `df.loc[datetime.now()] = lista`
- ✅ Cálculo de ID máximo: `df['id_venda'].max() + 1`
- ✅ Persistência de dados: `df.to_csv()`
- ✅ `st.success()` - Feedback ao usuário

#### **Projeto 04 - Dashboard de Vendas**
- ✅ `pd.merge()` - Mesclagem de DataFrames (PROCV)
- ✅ `df.reset_index()` / `df.set_index()` - Manipulação de índices
- ✅ Criação de colunas calculadas (comissão)
- ✅ `st.sidebar.date_input()` - Seleção de período
- ✅ Filtros por intervalo de datas
- ✅ `df.value_counts()` - Identificação de valores mais frequentes
- ✅ Agregações: `.sum()`, `.count()`
- ✅ `st.columns()` - Layout em colunas
- ✅ `st.metric()` - Exibição de métricas formatadas
- ✅ `st.markdown()` - Títulos e formatação
- ✅ `st.divider()` - Separação visual

#### **Projeto 05 - Tabela Dinâmica**
- ✅ `pd.pivot_table()` - Criação de tabelas dinâmicas
- ✅ Parâmetros dinâmicos: `index`, `columns`, `values`, `aggfunc`
- ✅ `st.sidebar.multiselect()` - Seleção múltipla para índices e colunas
- ✅ Funções de agregação configuráveis
- ✅ Cálculo de totais: `.sum(axis=0)` e `.sum(axis=1)`
- ✅ Adição de linhas e colunas de totais

## 📚 Conteúdo das Aulas

- **Aula 01-03**: Introdução e conceitos básicos
- **Aula 4**: Trabalhando com dados
- **Aula 5**: Manipulação de colunas
- **Aula 6**: Manipulação de linhas
- **Aula 7**: PROCV (mesclagem de tabelas com `pd.merge()`)
- **Aula 8**: Realizando cálculos e agregações
- **Aula 9**: Pivotando tabelas (`pivot_table()` e `groupby()`)

## 💡 Uso dos Datasets

Os datasets incluídos (`vendas.csv`, `produtos.csv`, `filiais.csv`) contêm dados de exemplo para prática dos exercícios e projetos.

## 📝 Notas

- Todos os arquivos CSV usam `;` como separador e `,` como separador decimal
- Os projetos Streamlit podem ser acessados no navegador após a execução (geralmente em `http://localhost:8501`)

## 🤝 Contribuindo

Este é um projeto educacional da Asimov Academy. Para sugestões ou melhorias, entre em contato com a instituição.

## 📄 Licença

Este projeto é parte do material didático da Asimov Academy.

