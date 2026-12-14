# Data Science | Unimed-BH & DIO

[PT-BR](README.md) | EN

Data analytics applied to commercial and operational performance, transforming sales records into financial indicators, trends and decision-support insights.

## BI platform | Python → PostgreSQL → Metabase

An executive view for clients and managers to track profitability, compare brands and investigate commercial and shipping performance. The [BI integration](bi/README.md) extends the original analysis with reproducible loading, advanced SQL and interactive exploration while preserving the course notebooks and spreadsheets.

```mermaid
flowchart LR
    A[AdventureWorks.xlsx · 904 rows] --> B[Python + Pandas · validation]
    B --> C[PostgreSQL · data and views]
    C --> D[SQL · JOINs, CTEs and Window Functions]
    C --> E[Metabase · KPIs and filters]
    D --> F[Source reconciliation]
```

### Executive dashboard

![Actual Metabase executive dashboard](assets/metabase/executive-overview.png)

Four KPIs — revenue, cost, profit and margin — and four charts cover monthly performance, profit by brand, units by product and average days between sale and shipment. **Year** and **Brand** filters update all questions. Dashboard labels are in Portuguese; monetary values retain the educational dataset's original units.

![Dashboard filtered to 2009 and Fabrikam](assets/metabase/filtered-2009-fabrikam.png)

These images are actual browser screenshots captured with Chrome and Playwright. Follow the [local setup guide](bi/README.md), then open **http://localhost:3000/dashboard/2** for this installation. Fresh installations print their dashboard ID. GitHub hosts the source and screenshots; the authenticated dashboard runs locally.

### Implementation and validation

The loader preserves source precision with Python `Decimal` and PostgreSQL `NUMERIC(18,4)`, checks nulls, duplicates, dates, quantities and financial identities, and reconciles imported rows with Excel. A transaction prevents partial loads, and reruns replace the same dataset. Metabase uses a dedicated read-only login; local credentials are excluded from Git.

The [SQL catalog](bi/queries.sql) covers JOINs, CTEs, subqueries, aggregations, `LAG`, `DENSE_RANK` and cumulative sums. [Test reports](bi/reports/README.md) record source validation, SQL execution, dashboard filter checks and browser automation. The [technical guide](bi/README.md) documents commands and design decisions.

### Business value

The complete dataset yields **5,984,606.14 revenue**, **2,486,783.05 cost**, **3,497,823.09 profit** and a **58.45% margin**. Fabrikam contributes **74.08% of profit**, supporting investigation of product and brand concentration. Profit declined **17.83% in 2009** compared with 2008; filters help examine each brand's contribution to the change.

The solution connects original records, calculations and management indicators through a verifiable workflow, supporting performance reviews and further investigation. The educational 2008–2009 dataset does not establish causes or measure customer delivery time. Metabase application settings use a persistent H2 database in a local single-instance demonstration; production deployment has not been validated.

---

## AdventureWorks | Business performance analytics

### Objective

Assess sales performance, identify the products and brands contributing to profitability, and analyze shipping efficiency.

### Development

Exploratory data analysis in Python with Pandas and Matplotlib, covering 904 records and 16 original columns. The workflow includes data inspection, missing-value checks, cost and profit calculations, aggregation by brand, product and period, and statistical analysis of shipping times.

### Financial performance

| Metric | Total |
| :--- | ---: |
| Revenue | 5,984,606.14 |
| Costs | 2,486,783.05 |
| Profit | 3,497,823.09 |
| Profit margin | 58.45% |

Monetary values are expressed in the original educational dataset units.

| Year | Profit |
| :--- | ---: |
| 2008 | 1,920,077.71 |
| 2009 | 1,577,745.38 |

Recorded profit declined by 17.83% in 2009 compared with 2008.

![Monthly profit in 2009](assets/charts/monthly-profit.png)

Fabrikam remained the largest profit contributor in both years, while Adventure Works and Contoso recorded growth.

![Profit by brand](assets/charts/profit-by-brand.png)

![Units sold by product](assets/charts/products-sold.png)

### Shipping efficiency

Average shipping time ranged from 8.47 to 8.66 days across brands, with observed individual shipping times ranging from 4 to 20 days.

![Shipping time distribution](assets/charts/shipping-boxplot.png)

The analysis consolidates financial and operational indicators to support further investigation into profitability, product mix and shipping variability.

[Analysis notebook](Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/Aula7_Analise_Exploratoria.ipynb) | [Dataset](Cusro_Python_Pandas_Digital_Innovation-master/datasets/AdventureWorks.xlsx)

## Regional sales | Commercial performance by city

### Objective and development

Combine five Excel sales datasets using Pandas and compare revenue and sales volume by city and period. The notebook covers data integration, type conversion, missing-value handling, revenue calculations and visualization.

| City | Revenue |
| :--- | ---: |
| Natal | 167,227.52 |
| Recife | 51,936.51 |
| Aracaju | 48,748.25 |
| Salvador | 40,596.73 |
| Fortaleza | 36,122.23 |
| **Total** | **344,631.24** |

Natal accounted for approximately 48.52% of consolidated revenue.

![Sales record frequency by city](assets/charts/regional-sales.png)

The chart displays record frequency, not revenue.

![Monthly product sales volume in 2019](assets/charts/monthly-products.png)

[Analysis notebook](Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/Pandas_Aula6_Visualizacao.ipynb) | [Datasets](Cusro_Python_Pandas_Digital_Innovation-master/datasets/)

## Relational data modeling

[MySQL Workbench model](Unimed_MySQL_WorkBench/Unimed.mwb)

## Technology stack

Python, Pandas, PostgreSQL, advanced SQL, Metabase, Docker Compose, Playwright, Chrome, Matplotlib, Jupyter Notebook, Google Colab, Excel, CSV, MySQL Workbench and Git.

## Getting started

```bash
git clone https://github.com/Andrehlb/Data-Science-Unimed_BH.git
cd Data-Science-Unimed_BH
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas matplotlib openpyxl notebook
jupyter notebook
```

Open notebooks in `Cusro_Python_Pandas_Digital_Innovation-master/Notebooks/`. Adjust dataset paths and Google Colab-specific calls for local execution. Older examples may require compatibility adjustments.

## Training and credits

Coursework and practical projects associated with Unimed-BH and Digital Innovation One (DIO). Results are derived from educational datasets, and charts are extracted from the versioned notebooks.

**André Luiz Barbosa** | [GitHub](https://github.com/Andrehlb) | [LinkedIn](https://www.linkedin.com/in/andrehlb/)
