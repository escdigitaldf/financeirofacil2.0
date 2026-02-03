# Arquitetura proposta (alto nível)

## Camadas
- **API/Backend**: serviços de domínio (empresas, contas, importação, conciliação).
- **Persistência**: banco relacional com transações e consistência forte.
- **UI**: dashboard e workflows de importação/conciliação.

## Fluxos críticos

### Importação de extrato
1. Upload OFX/CSV → validação.
2. Pré-visualização e ajustes de mapeamento.
3. Normalização e deduplicação.
4. Persistência como lançamentos bancários.

### Conciliação
1. Seleção de período e conta.
2. Matching automático por regras configuráveis.
3. Ajustes manuais e confirmação.
4. Registro de auditoria.

## Integrações futuras
- Webhooks de bancos ou provedores (Open Finance).
- Exportações para contabilidade.
