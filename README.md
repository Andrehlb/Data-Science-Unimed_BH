# Data Science | Unimed-BH & DIO

PT-BR | [EN](README.en.md)

Análise de dados aplicada ao desempenho comercial e operacional, com foco em transformar registros de vendas em indicadores financeiros, tendências de mercado e informações para tomada de decisão.

## AdventureWorks | Inteligência comercial e análise de desempenho

### Objetivo

Avaliar o desempenho das vendas, identificar os produtos e marcas que mais contribuem para os resultados financeiros e analisar a eficiência logística a partir dos prazos de envio.

### Desenvolvimento

A análise exploratória foi desenvolvida em Python, usando Pandas e Matplotlib. A base original contém 904 registros e 16 colunas. O processamento contempla inspeção de dados, verificação de valores ausentes, cálculo de custos e lucros, agregações por marca, produto e período, além de análise estatística dos prazos de envio.

```mermaid
flowchart LR
    A[Base Excel] --> B[Inspeção e preparação]
    B --> C[Cálculo de indicadores]
    C --> D[Análise exploratória]
    D --> E[Visualização e insights]
    E --> F[Exportação CSV]
```

### Desempenho financeiro

| Indicador | Total |
| :--- | ---: |
| Receita | 5.984.606,14 |
| Custos | 2.486.783,05 |
| Lucro | 3.497.823,09 |
| Margem de lucro sobre receita | 58,45% |

Valores monetários na unidade da base didática original. Margem calculada pela relação entre lucro e receita.

#### Evolução do lucro

| Ano | Lucro |
| :--- | ---: |
| 2008 | 1.920.077,71 |
| 2009 | 1.577.745,38 |

O lucro registrado em 2009 foi 17,83% inferior ao de 2008. A análise mensal permite investigar oscilações ao longo do período, sem atribuir causas não demonstradas pela base.

![Evolução mensal do lucro em 2009](assets/charts/monthly-profit.png)

#### Desempenho por marca

| Marca | Lucro em 2008 | Lucro em 2009 |
| :--- | ---: | ---: |
| Adventure Works | 306.641,16 | 405.395,08 |
| Contoso | 56.416,00 | 138.258,95 |
| Fabrikam | 1.557.020,55 | 1.034.091,35 |

Fabrikam apresentou o maior lucro nos dois anos, apesar da redução observada em 2009. Adventure Works e Contoso apresentaram crescimento no mesmo intervalo.

![Lucro por marca em 2009](assets/charts/profit-by-brand.png)

#### Volume de produtos vendidos

![Quantidade vendida por produto](assets/charts/products-sold.png)

A classificação por quantidade vendida permite identificar os produtos com maior volume comercial e apoiar avaliações de mix de produtos e planejamento de estoque.

### Eficiência logística

| Marca | Tempo médio de envio |
| :--- | ---: |
| Adventure Works | 8,66 dias |
| Contoso | 8,47 dias |
| Fabrikam | 8,51 dias |
| Menor prazo observado na base | 4 dias |
| Maior prazo observado na base | 20 dias |

![Distribuição dos prazos de envio](assets/charts/shipping-boxplot.png)

Os prazos médios por marca são próximos, mas a presença de registros com 20 dias indica a necessidade de investigar ocorrências de envio fora do padrão.

### Conclusões

A análise de 904 registros consolidou indicadores de receita, custo, lucro, desempenho por marca e prazo de envio. Os resultados permitem direcionar investigações sobre a redução do lucro, a concentração de resultados por marca e a variabilidade logística.

[Notebook completo](Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/Aula7_Analise_Exploratoria.ipynb) | [Base AdventureWorks](Cusro_Python_Pandas_Digital_Innovation-master/datasets/AdventureWorks.xlsx)

---

## Vendas regionais | Análise de desempenho por cidade

### Objetivo

Consolidar informações comerciais de cinco cidades para comparar receitas, acompanhar o volume de produtos vendidos e identificar diferenças de desempenho regional.

### Desenvolvimento

Cinco planilhas Excel foram integradas com Pandas, usando `pd.concat`. O notebook apresenta conversão de tipos, técnicas de tratamento de dados ausentes, cálculo de receita, agregação por cidade e período e visualizações com Matplotlib.

### Resultados comerciais

| Cidade | Receita |
| :--- | ---: |
| Natal | 167.227,52 |
| Recife | 51.936,51 |
| Aracaju | 48.748,25 |
| Salvador | 40.596,73 |
| Fortaleza | 36.122,23 |
| **Total** | **344.631,24** |

Natal concentra aproximadamente 48,52% da receita consolidada, destacando-se como a cidade com maior contribuição financeira na base analisada.

![Número de registros de vendas por cidade](assets/charts/regional-sales.png)

O gráfico acima mostra a frequência de registros por cidade; a tabela apresenta receita, uma métrica distinta.

### Evolução temporal

| Ano | Receita |
| :--- | ---: |
| 2018 | 118.176,53 |
| 2019 | 226.454,71 |

![Quantidade de produtos vendidos por mês em 2019](assets/charts/monthly-products.png)

A consolidação permite comparar resultados entre cidades e períodos, investigar sazonalidade e identificar oportunidades de aprofundamento da análise comercial.

[Notebook completo](Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/Pandas_Aula6_Visualizacao.ipynb) | [Bases de dados](Cusro_Python_Pandas_Digital_Innovation-master/datasets/)

---

## Modelagem de dados | MySQL Workbench

Modelo relacional em formato `.mwb`, disponível para inspeção no MySQL Workbench.

[Abrir modelo Unimed](Unimed_MySQL_WorkBench/Unimed.mwb)

## Tecnologias

| Tecnologia | Aplicação |
| :--- | :--- |
| Python | Processamento e análise de dados |
| Pandas | Integração, transformação e agregação |
| Matplotlib | Visualização de indicadores |
| Jupyter Notebook / Google Colab | Desenvolvimento de análises |
| Excel / CSV | Importação e exportação |
| MySQL Workbench | Modelagem relacional |
| Git / GitHub | Versionamento |

## Execução local

```bash
git clone https://github.com/Andrehlb/Data-Science-Unimed_BH.git
cd Data-Science-Unimed_BH
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas matplotlib openpyxl notebook
jupyter notebook
```

Os notebooks estão em `Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/`. Para execução local, ajuste os caminhos dos datasets e as chamadas específicas do Google Colab. Exemplos antigos podem exigir ajustes de compatibilidade com versões recentes das bibliotecas.

## Formação e créditos

Estudos e projetos práticos associados à formação em Data Science da Unimed-BH e Digital Innovation One (DIO), com materiais didáticos preservados. Os indicadores apresentados são resultados das bases educacionais, e os gráficos foram extraídos dos notebooks versionados.

**André Luiz Barbosa** | [GitHub](https://github.com/Andrehlb) | [LinkedIn](https://www.linkedin.com/in/andrehlb/)
