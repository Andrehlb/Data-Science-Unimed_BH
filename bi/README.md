# AdventureWorks | Metabase

Extensão de BI para os 904 registros da análise original. PostgreSQL, Python e Metabase em Docker Compose.

## Execução local

```bash
cd bi
cp .env.example .env
# Edite .env e defina uma senha local.
docker compose up -d postgres metabase
docker compose run --rm loader
```

Abra http://localhost:3000 e configure a conta administrativa local. Adicione PostgreSQL como fonte de dados: host `postgres`, porta `5432`, banco `analytics`, usuário `analytics`, senha definida em `.env`. Aguarde a sincronização do esquema.

Após cadastrar a fonte, execute na pasta `bi`:

```bash
python3 create_dashboard.py
```

O script solicita as credenciais da conta local e o ID da fonte, cria oito perguntas SQL e monta o dashboard. Execute uma vez para evitar duplicatas. A compatibilidade da API ainda precisa ser validada na instância local; se necessário, crie as perguntas manualmente usando [queries.sql](queries.sql).

## Indicadores esperados

904 registros, receita 5.984.606,14, custo 2.486.783,05 e lucro 3.497.823,09. O carregador valida os totais de referência antes de gravar os dados.

## Estado

Integração preparada no código. A execução em Docker e a criação efetiva do dashboard ainda precisam ser verificadas localmente. Não há instância publicada nem captura de dashboard Metabase executado.
