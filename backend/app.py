from typing import List, Optional
from uuid import UUID

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from backend.db import get_cursor

app = FastAPI(title="Financeiro Fácil API")


class EmpresaCreate(BaseModel):
    nome_fantasia: str
    razao_social: str
    cnpj: str
    moeda: str = "BRL"
    fuso_horario: str = "America/Sao_Paulo"


class Empresa(EmpresaCreate):
    id: UUID


class ContaBancariaCreate(BaseModel):
    empresa_id: UUID
    banco: str
    agencia: str
    numero: str
    tipo: str
    status: str = "ativa"
    saldo_inicial: float = 0.0


class ContaBancaria(ContaBancariaCreate):
    id: UUID


class PlanoContaCreate(BaseModel):
    empresa_id: UUID
    codigo: str
    descricao: str
    nivel: int
    parent_id: Optional[UUID] = None


class PlanoConta(PlanoContaCreate):
    id: UUID


class CentroCustoCreate(BaseModel):
    empresa_id: UUID
    codigo: str
    descricao: str


class CentroCusto(CentroCustoCreate):
    id: UUID


@app.get("/health")
def healthcheck():
    return {"status": "ok"}


@app.post("/empresas", response_model=Empresa)
def create_empresa(payload: EmpresaCreate):
    query = """
        INSERT INTO empresas (nome_fantasia, razao_social, cnpj, moeda, fuso_horario)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id, nome_fantasia, razao_social, cnpj, moeda, fuso_horario
    """
    with get_cursor() as cursor:
        cursor.execute(
            query,
            (
                payload.nome_fantasia,
                payload.razao_social,
                payload.cnpj,
                payload.moeda,
                payload.fuso_horario,
            ),
        )
        return cursor.fetchone()


@app.get("/empresas", response_model=List[Empresa])
def list_empresas():
    query = """
        SELECT id, nome_fantasia, razao_social, cnpj, moeda, fuso_horario
        FROM empresas
        ORDER BY nome_fantasia
    """
    with get_cursor() as cursor:
        cursor.execute(query)
        return cursor.fetchall()


@app.get("/empresas/{empresa_id}", response_model=Empresa)
def get_empresa(empresa_id: UUID):
    query = """
        SELECT id, nome_fantasia, razao_social, cnpj, moeda, fuso_horario
        FROM empresas
        WHERE id = %s
    """
    with get_cursor() as cursor:
        cursor.execute(query, (str(empresa_id),))
        result = cursor.fetchone()

    if not result:
        raise HTTPException(status_code=404, detail="Empresa não encontrada")

    return result


@app.post("/contas-bancarias", response_model=ContaBancaria)
def create_conta_bancaria(payload: ContaBancariaCreate):
    query = """
        INSERT INTO contas_bancarias (
            empresa_id, banco, agencia, numero, tipo, status, saldo_inicial
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING id, empresa_id, banco, agencia, numero, tipo, status, saldo_inicial
    """
    with get_cursor() as cursor:
        cursor.execute(
            query,
            (
                str(payload.empresa_id),
                payload.banco,
                payload.agencia,
                payload.numero,
                payload.tipo,
                payload.status,
                payload.saldo_inicial,
            ),
        )
        return cursor.fetchone()


@app.get("/contas-bancarias", response_model=List[ContaBancaria])
def list_contas_bancarias(empresa_id: Optional[UUID] = None):
    base_query = """
        SELECT id, empresa_id, banco, agencia, numero, tipo, status, saldo_inicial
        FROM contas_bancarias
    """
    filters = []
    params = []

    if empresa_id:
        filters.append("empresa_id = %s")
        params.append(str(empresa_id))

    if filters:
        base_query += " WHERE " + " AND ".join(filters)

    base_query += " ORDER BY banco, agencia, numero"

    with get_cursor() as cursor:
        cursor.execute(base_query, params)
        return cursor.fetchall()


@app.get("/contas-bancarias/{conta_id}", response_model=ContaBancaria)
def get_conta_bancaria(conta_id: UUID):
    query = """
        SELECT id, empresa_id, banco, agencia, numero, tipo, status, saldo_inicial
        FROM contas_bancarias
        WHERE id = %s
    """
    with get_cursor() as cursor:
        cursor.execute(query, (str(conta_id),))
        result = cursor.fetchone()

    if not result:
        raise HTTPException(status_code=404, detail="Conta bancária não encontrada")

    return result


@app.post("/plano-contas", response_model=PlanoConta)
def create_plano_conta(payload: PlanoContaCreate):
    query = """
        INSERT INTO plano_contas (empresa_id, codigo, descricao, nivel, parent_id)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id, empresa_id, codigo, descricao, nivel, parent_id
    """
    with get_cursor() as cursor:
        cursor.execute(
            query,
            (
                str(payload.empresa_id),
                payload.codigo,
                payload.descricao,
                payload.nivel,
                str(payload.parent_id) if payload.parent_id else None,
            ),
        )
        return cursor.fetchone()


@app.get("/plano-contas", response_model=List[PlanoConta])
def list_plano_contas(empresa_id: Optional[UUID] = None):
    base_query = """
        SELECT id, empresa_id, codigo, descricao, nivel, parent_id
        FROM plano_contas
    """
    filters = []
    params = []

    if empresa_id:
        filters.append("empresa_id = %s")
        params.append(str(empresa_id))

    if filters:
        base_query += " WHERE " + " AND ".join(filters)

    base_query += " ORDER BY codigo"

    with get_cursor() as cursor:
        cursor.execute(base_query, params)
        return cursor.fetchall()


@app.get("/plano-contas/{plano_id}", response_model=PlanoConta)
def get_plano_conta(plano_id: UUID):
    query = """
        SELECT id, empresa_id, codigo, descricao, nivel, parent_id
        FROM plano_contas
        WHERE id = %s
    """
    with get_cursor() as cursor:
        cursor.execute(query, (str(plano_id),))
        result = cursor.fetchone()

    if not result:
        raise HTTPException(status_code=404, detail="Plano de contas não encontrado")

    return result


@app.post("/centros-custo", response_model=CentroCusto)
def create_centro_custo(payload: CentroCustoCreate):
    query = """
        INSERT INTO centros_custo (empresa_id, codigo, descricao)
        VALUES (%s, %s, %s)
        RETURNING id, empresa_id, codigo, descricao
    """
    with get_cursor() as cursor:
        cursor.execute(
            query,
            (str(payload.empresa_id), payload.codigo, payload.descricao),
        )
        return cursor.fetchone()


@app.get("/centros-custo", response_model=List[CentroCusto])
def list_centros_custo(empresa_id: Optional[UUID] = None):
    base_query = """
        SELECT id, empresa_id, codigo, descricao
        FROM centros_custo
    """
    filters = []
    params = []

    if empresa_id:
        filters.append("empresa_id = %s")
        params.append(str(empresa_id))

    if filters:
        base_query += " WHERE " + " AND ".join(filters)

    base_query += " ORDER BY codigo"

    with get_cursor() as cursor:
        cursor.execute(base_query, params)
        return cursor.fetchall()


@app.get("/centros-custo/{centro_id}", response_model=CentroCusto)
def get_centro_custo(centro_id: UUID):
    query = """
        SELECT id, empresa_id, codigo, descricao
        FROM centros_custo
        WHERE id = %s
    """
    with get_cursor() as cursor:
        cursor.execute(query, (str(centro_id),))
        result = cursor.fetchone()

    if not result:
        raise HTTPException(status_code=404, detail="Centro de custo não encontrado")

    return result
