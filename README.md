# Data Science | Unimed-BH & DIO

PT-BR | [EN](README.en.md)

Repositório de estudos e projetos práticos associados à formação em Data Science da Unimed-BH e Digital Innovation One (DIO). Reúne exercícios de programação, análise exploratória de dados (EDA), tratamento de bases tabulares, visualização de indicadores de negócio e modelagem relacional.

## Projetos práticos e estudos de caso

### 1. AdventureWorks | Análise exploratória de vendas

**Contexto:** análise de uma base didática de transações comerciais para compreender receitas, custos, lucros e prazos de envio.

**Ação:** leitura de planilha Excel com Pandas, inspeção dos tipos de dados e valores ausentes, cálculo de custo e lucro, agregação por ano, marca e produto, visualização de tendências e identificação de valores atípicos no tempo de envio.

**Resultados registrados no notebook:**

| Indicador | Resultado |
| --- | ---: |
| Registros analisados | 904 |
| Colunas na base original | 16 |
| Receita total | 5.984.606,14 |
| Custo total | 2.486.783,05 |
| Lucro total | 3.497.823,09 |
| Tempo médio de envio por marca | 8,47 a 8,66 dias |

Valores monetários expressos na unidade da base didática original.

**Evidência:** [Notebook de análise exploratória](Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/Aula7_Analise_Exploratoria.ipynb) | [Dataset AdventureWorks](Cusro_Python_Pandas_Digital_Innovation-master/datasets/AdventureWorks.xlsx).

O notebook também contém código para exportação dos dados tratados em CSV e gráficos de barras, séries temporais, histogramas e boxplots.

### 2. Consolidação e visualização de vendas regionais

**Contexto:** cinco planilhas de vendas referentes a Aracaju, Fortaleza, Natal, Recife e Salvador.

**Ação:** integração das bases com `pd.concat`, conversão de tipos, exercícios de tratamento de valores ausentes, cálculo de receitas, agrupamento por cidade e período e criação de gráficos com Pandas e Matplotlib.

**Resultado:** fluxo analítico que reúne cinco fontes tabulares e apresenta indicadores de vendas e receitas por localização e período.

**Evidência:** [Notebook de visualização](Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/Pandas_Aula6_Visualizacao.ipynb) | [Bases de dados](Cusro_Python_Pandas_Digital_Innovation-master/datasets/).

### 3. Modelagem relacional | MySQL Workbench

Artefato de modelagem de banco de dados relacional em formato `.mwb`, acompanhado de arquivo de backup. O modelo pode ser aberto no MySQL Workbench para inspeção.

**Evidência:** [Modelo Unimed.mwb](Unimed_MySQL_WorkBench/Unimed.mwb).

## Tecnologias e competências

| Tecnologia | Aplicação |
| --- | --- |
| Python | Programação e processamento de dados |
| Pandas | Limpeza, transformação, agregação e análise de dados |
| Matplotlib | Visualização de indicadores e distribuições |
| Jupyter Notebook / Google Colab | Análises interativas e documentação |
| Excel / CSV | Importação e exportação de dados |
| MySQL Workbench | Modelagem relacional |
| Git / GitHub | Versionamento de materiais e exercícios |

## Conteúdo do curso

Fundamentos de Python, tipos de dados, listas, tuplas, dicionários, condicionais, laços de repetição, manipulação de strings, Pandas, arquivos Excel, datas, visualização e análise exploratória.

## Estrutura do repositório

```text
Data-Science-Unimed_BH/
├── Cusro_Python_Pandas_Digital_Innovation-master/
│   ├── Notebooks/
│   ├── Slides/
│   └── datasets/
├── Unimed_BH/Python/
├── Unimed_MySQL_WorkBench/
├── assets/
└── README.md
```

## Como explorar os notebooks

```bash
git clone https://github.com/Andrehlb/Data-Science-Unimed_BH.git
cd Data-Science-Unimed_BH
python -m venv .venv
source .venv/bin/activate
python -m pip install pandas matplotlib openpyxl jupyter
jupyter notebook
```

Abra os notebooks na pasta indicada acima. Para execução local, ajuste os caminhos dos datasets e substitua chamadas específicas do Google Colab, como `files.upload()`. Alguns exemplos antigos podem exigir adaptação para versões recentes de Pandas e Matplotlib. A execução integral não foi validada nesta revisão documental.

## Créditos

André Luiz Barbosa | [GitHub](https://github.com/Andrehlb) | [LinkedIn](https://www.linkedin.com/in/andrehlb/)

Materiais educacionais do curso de Python e Pandas da Digital Innovation One (DIO), preservados com sua identificação original.
