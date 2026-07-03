import json

def lambda_handler(event, context):

    body = event["pedido"]

    if len(body) < 5:

        return {
            "status": "erro",
            "mensagem": "Pedido inválido"
        }

    return {
        "status": "ok",
        "pedido": body
    }