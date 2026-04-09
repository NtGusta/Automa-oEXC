
def validar_lista_tarefas(response) -> None:
    
   
    dados = response.json()
 
    
    assert isinstance(dados, list), (
        f"Esperava uma lista (array JSON), mas recebeu: "
        f"{type(dados).__name__!r}. Conteúdo retornado: {dados}"
    )
 
    
    assert len(dados) > 0, (
        "A lista de tarefas retornada está vazia; "
        "não há itens para validar."
    )
 
    
    chave_presente = any("completed" in tarefa for tarefa in dados)
    assert chave_presente, (
        "Nenhuma das tarefas retornadas contém a chave 'completed'. "
        f"Chaves encontradas no primeiro item: {list(dados[0].keys())}"
    )