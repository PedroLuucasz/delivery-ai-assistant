import re

def lambda_handler(event, context):
    pedido = event["pedido"].lower()

    produtos = []

    if "pizza" in pedido:
        quantidade = 1

        numeros = {
            "uma": 1,
            "um": 1,
            "duas": 2,
            "dois": 2,
            "três": 3,
            "tres": 3,
            "quatro": 4
        }

        for palavra, numero in numeros.items():
            if palavra in pedido:
                quantidade = numero

        sabor = "Pizza"

        if "calabresa" in pedido:
            sabor = "Pizza Calabresa"

        elif "frango" in pedido:
            sabor = "Pizza Frango"

        elif "portuguesa" in pedido:
            sabor = "Pizza Portuguesa"

        produtos.append({
            "nome": sabor,
            "quantidade": quantidade
        })

    if "coca" in pedido:

        produtos.append({
            "nome": "Coca-Cola 2L",
            "quantidade": 1
        })

    if "hambúrguer" in pedido or "hamburguer" in pedido:

        produtos.append({
            "nome": "Hambúrguer",
            "quantidade": 1
        })

    return {
        "produtos": produtos
    }