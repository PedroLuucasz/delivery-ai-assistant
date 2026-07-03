from lambdas.validate_order.app import lambda_handler

evento = {
    "pedido": "Quero duas pizzas de calabresa"
}

print(lambda_handler(evento, None))