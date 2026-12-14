# Data Science | Unimed-BH & DIO

[PT-BR](README.md) | EN

Coursework and practical case studies in data analysis, data visualization and relational database modeling, associated with Unimed-BH and Digital Innovation One (DIO).

## Case studies

### AdventureWorks | Exploratory sales analysis

Analysis of 904 records and 16 original columns using Python, Pandas and Matplotlib. The notebook calculates revenue, costs, profit and shipping times, aggregates metrics by product, brand and period, checks missing values and identifies outliers.

| Metric | Recorded result |
| --- | ---: |
| Revenue | 5,984,606.14 |
| Cost | 2,486,783.05 |
| Profit | 3,497,823.09 |
| Average shipping time by brand | 8.47–8.66 days |

Monetary values are expressed in the original educational dataset units.

[Analysis notebook](Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/Aula7_Analise_Exploratoria.ipynb) | [Dataset](Cusro_Python_Pandas_Digital_Innovation-master/datasets/AdventureWorks.xlsx)

### Regional sales analysis

Consolidation of five spreadsheets covering Aracaju, Fortaleza, Natal, Recife and Salvador, with data type conversion, missing-value handling, revenue calculation and visualization by city and period.

[Visualization notebook](Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/Pandas_Aula6_Visualizacao.ipynb)

### Relational database modeling

[MySQL Workbench model](Unimed_MySQL_WorkBench/Unimed.mwb).

## Technology stack

Python, Pandas, Matplotlib, Jupyter Notebook, Google Colab, Excel, CSV, MySQL Workbench and Git.

## Getting started

```bash
git clone https://github.com/Andrehlb/Data-Science-Unimed_BH.git
cd Data-Science-Unimed_BH
python -m venv .venv
source .venv/bin/activate
python -m pip install pandas matplotlib openpyxl jupyter
jupyter notebook
```

Open the notebooks in `Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/`. Adjust dataset paths and Google Colab-specific calls for local execution. Older examples may require dependency compatibility adjustments. Full execution has not been verified in this documentation review.

## Credits

André Luiz Barbosa | [GitHub](https://github.com/Andrehlb) | [LinkedIn](https://www.linkedin.com/in/andrehlb/)

Educational materials from the DIO Python and Pandas course retain their original attribution. Results refer to educational case studies.
