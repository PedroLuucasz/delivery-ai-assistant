# Delivery AI Assistant

Projeto desenvolvido durante um desafio da DIO com o objetivo de praticar conceitos de arquiteturas serverless e inteligência artificial utilizando a proposta apresentada nas aulas.

## Sobre o projeto

A ideia é simular um assistente de delivery capaz de receber um pedido em linguagem natural, validar as informações e organizar os produtos em um formato estruturado.

Como não possuo uma conta AWS, a integração com os serviços foi simulada localmente, mantendo a mesma estrutura utilizada em uma aplicação que utilizaria AWS Step Functions, AWS Lambda e Amazon Bedrock.

## Estrutura do projeto

```
delivery-ai-assistant
│
├── lambdas
│   ├── validate_order
│   ├── ai_interpreter
│   ├── create_order
│   └── response
│
├── stepfunctions
├── events
├── template.yaml
└── README.md
```

## Tecnologias

- Python
- Git
- GitHub
- JSON

## Funcionalidades

- Validação de pedidos
- Interpretação do pedido
- Organização dos produtos em JSON
- Simulação do fluxo de um assistente de delivery

## Como executar

Clone o repositório:

```bash
git clone https://github.com/PedroLuucasz/delivery-ai-assistant.git
```

Entre na pasta do projeto:

```bash
cd delivery-ai-assistant
```

Crie um ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente:

Windows

```bash
.venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute os testes:

```bash
py test.py
```

ou

```bash
py test_ai.py
```

## Observações

Este projeto foi desenvolvido para fins de estudo. A estrutura foi organizada pensando em uma futura integração com os serviços da AWS, porém a execução foi realizada localmente.

## Autor

Pedro Lucas
