# Verificação da integração

Execução local em 14/12/2026. Os arquivos deste diretório registram as verificações executadas contra a planilha original, PostgreSQL 16 e Metabase v0.52.12.

| Verificação | Registro |
| :--- | :--- |
| 10 testes automatizados de origem e inicialização do Metabase | [source-tests.txt](source-tests.txt) |
| 9 consultas SQL, reconciliação linha a linha, identidades financeiras e permissões de leitura | [sql-validation.json](sql-validation.json) |
| 56 execuções de perguntas: 8 perguntas × 7 cenários de filtros | [dashboard-validation.json](dashboard-validation.json) |
| KPIs no Chrome, visão completa e recorte 2009/Fabrikam | [browser-validation.json](browser-validation.json) |
| Reexecução da carga e do provisionamento sem duplicação | [rerun-validation.json](rerun-validation.json) |

O total de receita preservado no banco é `5984606.1426`, o custo é `2486783.0500` e o lucro é `3497823.0926`. Apresentados com duas casas: **5.984.606,14**, **2.486.783,05** e **3.497.823,09**. A base contém **904 linhas**, sem valores ausentes ou linhas duplicadas. A verificação SQL inclui o SHA-256 do Excel e confirma igualdade dos registros importados com a origem.

Os cenários de filtros cobrem a base completa, 2008, 2009, Fabrikam, 2009/Fabrikam, 2008/Contoso e 1999 sem registros. As perguntas são comparadas com SQL independente executado no PostgreSQL pela API do Metabase. A automação de navegador confirma os indicadores visíveis e o recorte por parâmetros da URL, usando o mesmo mapeamento dos filtros do dashboard.

A auditoria inicial encontrou Docker 29.10.1 e Compose v5.8.0 instalados, mas o daemon estava inativo. O usuário iniciou o serviço; os recursos novos usam o projeto Compose `unimed-bi`. PostgreSQL permanece sem porta publicada no hospedeiro; Metabase responde apenas em `127.0.0.1:3000`. A imagem Python usa 3.12; os testes locais também foram executados no ambiente virtual com Python 3.10.12.

A revisão visual levou à exibição dos valores completos nos KPIs e a barras horizontais para os nomes dos produtos. A verificação de reexecução identificou que o token de configuração do Metabase pode continuar presente após a instalação; o provisionamento passou a autenticar primeiro e há testes de regressão para esse comportamento.

[Dashboard local](http://localhost:3000/dashboard/2) · [Capturas reais](../../assets/metabase/) · [Comandos para reproduzir](../README.md)

A demonstração requer os containers locais em execução. Não há publicação do Metabase na internet. O armazenamento H2 das configurações atende à demonstração local de uma instância; disponibilidade, backups e implantação de produção não foram avaliados. A base educacional cobre 2008–2009 e não sustenta conclusões causais nem mede entrega ao cliente.
