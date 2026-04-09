import asyncio
import time
 
import pytest
import pytest_asyncio
import httpx
from httpx import ASGITransport
 
from api_pagamentos import app
 
pytestmark = pytest.mark.asyncio
 
 

@pytest_asyncio.fixture
async def cliente_asgi():
  
    transport = ASGITransport(app=app)
    async with httpx.AsyncClient(
        transport=transport,
        base_url="http://testserver",
        timeout=10.0,           
    ) as client:
        yield client
 
 
async def _disparar_requisicoes(
    cliente: httpx.AsyncClient,
    n: int,
) -> tuple[list[httpx.Response], float]:
    
    tarefas = [cliente.get("/processar") for _ in range(n)]
 
    inicio = time.perf_counter()
    respostas = await asyncio.gather(*tarefas)
    duracao = time.perf_counter() - inicio
 
    return list(respostas), duracao
 
 
@pytest.mark.parametrize(
    "n_requisicoes",
    [5, 20, 50],
    ids=["5_reqs", "20_reqs", "50_reqs"],
)
async def test_performance_requisicoes_simultaneas(
    cliente_asgi: httpx.AsyncClient,
    n_requisicoes: int,
) -> None:

    LIMITE_SEGUNDOS = 3.5
    CORPO_ESPERADO  = {"status": "pagamento_aprovado"}
 
    respostas, duracao = await _disparar_requisicoes(cliente_asgi, n_requisicoes)
 
    status_incorretos = [
        (i, r.status_code)
        for i, r in enumerate(respostas)
        if r.status_code != 200
    ]
    assert not status_incorretos, (
        f"Requisições com status inesperado (índice, código): {status_incorretos}"
    )
 
    corpos_incorretos = [
        (i, r.json())
        for i, r in enumerate(respostas)
        if r.json() != CORPO_ESPERADO
    ]
    assert not corpos_incorretos, (
        f"Respostas com corpo inesperado (índice, corpo): {corpos_incorretos}"
    )
 
    assert duracao < LIMITE_SEGUNDOS, (
        f"{n_requisicoes} requisições simultâneas levaram {duracao:.3f}s, "
        f"excedendo o limite de {LIMITE_SEGUNDOS}s. "
        "Verifique se o endpoint está bloqueando o event loop."
    )
 
    print(
        f"\n  ✔  {n_requisicoes:>2} requisições | "
        f"tempo: {duracao:.3f}s | "
        f"limite: {LIMITE_SEGUNDOS}s | "
        f"todas com status 200"
    )