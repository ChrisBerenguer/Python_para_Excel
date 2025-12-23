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
├── Aula10_Graficos_Plotly.ipynb
├── Gestao_Inovacao/
│   └── app.py
├── Projetos/
│   ├── Projeto01_tabela.py
│   ├── Projeto02_sidebar.py
│   ├── Projeto03_CRUD.py
│   ├── Projeto04_view_vendas.py
│   ├── Projeto05_Tabela_Dinamica.py
│   └── Projeto06_Graficos.py
├── datasets/
│   ├── vendas.csv
│   ├── vendas.xlsx
│   ├── produtos.csv
│   ├── produtos.xlsx
│   ├── filiais.csv
│   └── filiais.xlsx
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

Dashboard interativo de vendas:

```bash
streamlit run .\Projetos\Projeto04_view_vendas.py
```

### Projeto 05 - Tabela Dinâmica

Tabela dinâmica configurável com pandas:

```bash
streamlit run .\Projetos\Projeto05_Tabela_Dinamica.py
```

### Projeto 06 - Gráficos com Plotly

Gráficos de linha e pizza filtrados por data:

```bash
streamlit run .\Projetos\Projeto06_Graficos.py
```

## 📚 Conteúdo das Aulas

- **Aula 01-03**: Introdução e conceitos básicos
- **Aula 4**: Trabalhando com dados
- **Aula 5**: Manipulação de colunas
- **Aula 6**: Manipulação de linhas
- **Aula 7**: PROCV/mesclagem de tabelas
- **Aula 8**: Cálculos e agregações
- **Aula 9**: Tabelas dinâmicas e groupby
- **Aula 10**: Gráficos interativos com Plotly

## 💡 Uso dos Datasets

Os datasets incluídos (`vendas.csv`, `produtos.csv`, `filiais.csv`) contêm dados de exemplo para prática dos exercícios e projetos.

## 📝 Notas

- Todos os arquivos CSV usam `;` como separador e `,` como separador decimal
- Os projetos Streamlit podem ser acessados no navegador após a execução (geralmente em `http://localhost:8501`)

## 🤝 Contribuindo

Este é um projeto educacional da Asimov Academy. Para sugestões ou melhorias, entre em contato com a instituição.

## 📄 Licença

Este projeto é parte do material didático da Asimov Academy.

