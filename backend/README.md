# Backend - Financeiro Fácil API

## Requisitos
- Python 3.11+
- PostgreSQL

## Configuração
1. Instale dependências:
   ```bash
   pip install -r backend/requirements.txt
   ```
2. Exporte a variável de ambiente:
   ```bash
   export DATABASE_URL="postgresql://usuario:senha@localhost:5432/financeiro"
   ```
3. Execute o schema inicial (em `db/schema.sql`).

## Execução
```bash
uvicorn backend.app:app --reload
```

## Endpoints iniciais
- `GET /health`
- `POST /empresas`
- `GET /empresas`
- `GET /empresas/{empresa_id}`
- `POST /contas-bancarias`
- `GET /contas-bancarias`
- `GET /contas-bancarias/{conta_id}`
- `POST /plano-contas`
- `GET /plano-contas`
- `GET /plano-contas/{plano_id}`
- `POST /centros-custo`
- `GET /centros-custo`
- `GET /centros-custo/{centro_id}`
