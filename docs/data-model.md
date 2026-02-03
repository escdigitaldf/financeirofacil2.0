# Modelo de dados (conceitual)

## Entidades principais

### Empresa
- id
- nome_fantasia
- razao_social
- cnpj
- moeda
- fuso_horario

### ContaBancaria
- id
- empresa_id
- banco
- agencia
- numero
- tipo
- status
- saldo_inicial

### LancamentoBancario
- id
- conta_bancaria_id
- data
- valor
- tipo (credito/debito)
- documento
- descricao
- hash_deduplicacao

### Conciliacao
- id
- lancamento_bancario_id
- origem (manual/automatica)
- status (pendente/conciliado/revisado)
- data_conciliacao

### PlanoConta
- id
- empresa_id
- codigo
- descricao
- nivel
- parent_id

### CentroCusto
- id
- empresa_id
- codigo
- descricao

### MovimentacaoFinanceira
- id
- empresa_id
- plano_conta_id
- centro_custo_id
- valor
- data
- origem (manual/importacao)
- referencia

## Relações
- Empresa 1:N ContaBancaria
- ContaBancaria 1:N LancamentoBancario
- LancamentoBancario 1:1 Conciliacao
- Empresa 1:N PlanoConta
- Empresa 1:N CentroCusto
- Empresa 1:N MovimentacaoFinanceira
