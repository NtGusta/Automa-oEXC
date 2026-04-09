from fastapi import FastAPI
import asyncio
 
app = FastAPI(
    title="API de Pagamentos",
    description="Microsserviço de processamento assíncrono de pagamentos.",
    version="1.0.0",
)
 
 
@app.get(
    "/processar",
    summary="Processa um pagamento",
    response_description="Confirmação de aprovação do pagamento",
)
async def processar_pagamento() -> dict:
    """
    Endpoint assíncrono que simula o processamento de um pagamento.
 
    O ``asyncio.sleep`` representa uma operação de I/O demorada
    (ex.: consulta a um gateway de pagamento externo).  Por ser
    **não-bloqueante**, o event loop continua livre para atender
    outras requisições simultâneas enquanto aguarda — o que torna
    o tempo total de N chamadas paralelas próximo de 1,5 s,
    independente de N.
    """
    await asyncio.sleep(1.5)  # Simula um processamento demorado
    return {"status": "pagamento_aprovado"}