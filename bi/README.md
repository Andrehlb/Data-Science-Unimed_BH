# AdventureWorks | Plataforma de análise comercial

Integração local para transformar a planilha didática original em indicadores exploráveis por gestores. Python/Pandas validam a origem, PostgreSQL centraliza os cálculos e Metabase apresenta receita, custos, lucro, margem, mix de produtos e prazos de envio.

## Executar

Na raiz do repositório, com Docker e Docker Compose disponíveis:

```bash
python3 bi/init_env.py
docker compose --project-directory bi up -d postgres metabase
docker compose --project-directory bi build loader dashboard
docker compose --project-directory bi run --rm loader
docker compose --project-directory bi run --rm loader python validate.py
docker compose --project-directory bi run --rm dashboard
```

Abra o endereço informado pelo último comando, em `http://localhost:3000/dashboard/<id>`. O script configura a conta local, a conexão PostgreSQL, uma coleção, oito perguntas e um dashboard com filtros de ano e marca. Reexecutá-lo atualiza os mesmos objetos. O primeiro início do Metabase pode demorar alguns minutos.

As credenciais são geradas em `bi/.env`, com permissão `0600`, e ignoradas pelo Git e pelo contexto de build. Consulte esse arquivo apenas localmente para entrar no Metabase; nunca o inclua em capturas, commits ou mensagens. `.env.example` contém somente exemplos. Para alterar a porta, edite `METABASE_PORT` antes de iniciar os serviços. Se já tiver um `.env` antigo, acrescente as variáveis novas com valores próprios; o gerador preserva arquivos existentes.

## Arquitetura e decisões

```mermaid
flowchart LR
    Excel[Excel original · somente leitura] --> ETL[Python + Pandas · validação]
    ETL --> PG[PostgreSQL 16 · sales]
    PG --> Views[Views · sales_metrics e brand_metrics]
    Views --> SQL[SQL analítico · reconciliação]
    Views --> MB[Metabase · acesso de leitura]
    MB --> Dashboard[Dashboard · filtros Ano e Marca]
```

- Cada registro mantém o grão da linha original da planilha. São 904 linhas; número de venda não é chave única. IDs de produtos e marcas são usados no JOIN analítico para evitar multiplicar valores.
- Campos monetários usam `Decimal` no Python e `NUMERIC(18,4)` no banco. Receita original: `5984606.1426`; lucro original: `3497823.0926`. O arredondamento acontece na apresentação, preservando o total esperado de `5984606.14` e `3497823.09`.
- Custo = custo unitário × quantidade; lucro = receita − custo; margem = lucro / receita. Receita também é reconciliada com preço × quantidade − desconto.
- Carga integral transacional: valida antes de gravar e novamente no PostgreSQL; falhas provocam rollback. Reexecução substitui as mesmas 904 linhas.
- Metabase usa `analytics_reader`, com SELECT e sem INSERT, UPDATE ou DELETE. PostgreSQL não publica porta no hospedeiro. Apenas Metabase publica `127.0.0.1:3000`.
- Rede, containers e volumes têm prefixo `unimed-bi`. Nenhum comando de limpeza global é necessário.
- Metabase v0.52.12 foi mantido para esta demonstração local. Seu banco de aplicação H2 persiste no volume `mbdata`; esse arranjo de instância única não foi validado para produção. Os dados analíticos persistem em `pgdata`.

## Consultas e validação

[queries.sql](queries.sql) reúne KPIs, agregações mensais, JOIN de produtos/marcas, CTEs, subquery de produtos acima da média, contribuição por marca, `LAG`, `DENSE_RANK` e soma acumulada com `SUM OVER`. [validate.py](validate.py) executa as nove consultas e reconcilia as linhas e os totais com o Excel, verificando também as permissões do usuário do Metabase.

```bash
python3 -m venv bi/.venv
bi/.venv/bin/python -m pip install -r bi/requirements-browser.txt
bi/.venv/bin/python -m unittest discover -s bi -p 'test_*.py' -v
docker compose --project-directory bi run --rm dashboard python validate_dashboard.py
bi/.venv/bin/python bi/capture_dashboard.py
```

O teste de navegador requer Google Chrome instalado e usa Playwright. A sessão fica somente em memória. As capturas reais são gravadas em [assets/metabase](../assets/metabase/). Para outro navegador Chromium, adapte a opção `channel` no script. O teste da API compara as perguntas com consultas independentes para filtros individuais, combinados e sem registros.

## Operação local

```bash
docker compose --project-directory bi ps
docker compose --project-directory bi logs --tail 30 metabase
docker compose --project-directory bi stop
```

O último comando pausa apenas este projeto, preservando os volumes. A apresentação exige que os dois serviços estejam em execução. GitHub hospeda o código e as imagens; o dashboard autenticado roda no computador local.

## Leitura de negócio

Os indicadores permitem acompanhar rentabilidade, comparar marcas e períodos e investigar concentração de resultados e variações logísticas. A base é educacional, cobre 2008–2009 e não permite atribuir causalidade à queda de lucro nem medir prazo de entrega ao cliente: a métrica logística é o intervalo entre venda e envio. Valores monetários seguem a unidade original, sem assumir reais ou dólares.

Relatórios verificáveis de execução ficam em [reports](reports/). Os notebooks, planilhas e materiais da formação permanecem preservados.
