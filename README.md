# Financeiro Fácil 2.0

Sistema de gestão financeira voltado para empresas, com foco em conciliação bancária, importação de extratos, controle de contas bancárias, gestão de plano de contas e gestão multiempresas.

## Objetivo
Entregar uma base sólida para evolução do produto com requisitos claros, módulos definidos e fluxos-chave descritos, permitindo que a implementação comece com alinhamento de escopo.

## Escopo funcional (macro)
- **Conciliação bancária** com matching automático e manual.
- **Importação de extrato bancário** (OFX/CSV) com validação e pré-visualização.
- **Controle de contas bancárias** (saldos, limites, reconciliação, status).
- **Gestão de plano de contas** com hierarquia e centro de custos.
- **Gestão de empresas** com segregação de dados e permissões por empresa.

## Banco de dados
- Esquema inicial em `db/schema.sql` com as entidades principais e índices essenciais.
- Estrutura preparada para multiempresa, conciliação bancária e auditoria.

## Próximos passos
1. Validar regras de negócio descritas em `docs/requirements.md`.
2. Definir stack e padrões de arquitetura descritos em `docs/architecture.md`.
3. Implementar modelo de dados com base em `docs/data-model.md`.
4. Criar serviços e APIs com base no esquema em `db/schema.sql`.

## Backend inicial
Veja instruções e endpoints iniciais em `backend/README.md`.
