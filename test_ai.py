from lambdas.ai_interpreter.app import lambda_handler

evento = {
    "pedido": "Quero duas pizzas de calabresa e uma coca de 2 litros"
}

resultado = lambda_handler(evento, None)

print(resultado)