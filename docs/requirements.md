# Requisitos do Sistema de Gestão Financeira

## Personas e permissões
- **Admin da plataforma**: gerencia empresas, usuários e planos.
- **Gestor financeiro**: cadastra contas, plano de contas, importa extratos, concilia.
- **Contabilidade**: consulta relatórios e exportações.

## Módulos e regras principais

### 1) Gestão de empresas
- Cada empresa possui dados fiscais, moeda padrão, fuso horário e contas bancárias vinculadas.
- Configuração de permissões por papel e por empresa.
- Auditoria básica de operações críticas (importação, conciliação, ajustes de saldo).

### 2) Controle de contas bancárias
- Cadastro de contas com banco, agência, número, tipo e status.
- Registro de saldo inicial e conciliação com saldo de extrato.
- Bloqueio de movimentações quando a conta estiver inativa.

### 3) Importação de extrato bancário
- Suporte a **OFX** e **CSV** (mapeamento de colunas customizável).
- Validação de duplicidade por chave (data, valor, documento, descrição).
- Pré-visualização e confirmação antes de persistir.
- Tratamento de lançamentos com sinal (crédito/débito) de forma padronizada.

### 4) Conciliação bancária
- **Matching automático** por regras: valor, data, referência, documento.
- Tolerância configurável de datas (ex: ±2 dias) e arredondamento.
- Workflow: pendente → conciliado → revisado.
- Desfazer conciliação com trilha de auditoria.

### 5) Plano de contas e centro de custos
- Estrutura hierárquica (níveis).
- Vinculação de lançamentos a contas e centros de custos.
- Bloqueio de exclusão se houver movimentações vinculadas.

## Relatórios essenciais
- Extrato por conta e período.
- Conciliação (pendentes x conciliados).
- DRE simplificada por período.

## Não funcionais
- Multiempresa com isolamento de dados.
- Logs de auditoria para ações críticas.
- Exportação em CSV para relatórios.
