import json
import os
from openai import OpenAI
from src.metrics import (
    total_revenue, total_orders, average_ticket,
    unique_customers, cancellation_rate
)

TOOLS = [
    {"type": "function", "function": {
        "name": "total_revenue",
        "description": "Calcula a receita total dos pedidos concluídos.",
        "parameters": {"type": "object", "properties": {
            "categoria": {"type": "string", "description": "Categoria ou Todas"}
        }, "required": []}
    }},
    {"type": "function", "function": {
        "name": "total_orders",
        "description": "Conta os pedidos concluídos.",
        "parameters": {"type": "object", "properties": {
            "categoria": {"type": "string", "description": "Categoria ou Todas"}
        }, "required": []}
    }},
    {"type": "function", "function": {
        "name": "average_ticket",
        "description": "Calcula o ticket médio dos pedidos concluídos.",
        "parameters": {"type": "object", "properties": {
            "categoria": {"type": "string", "description": "Categoria ou Todas"}
        }, "required": []}
    }},
    {"type": "function", "function": {
        "name": "unique_customers",
        "description": "Conta clientes únicos com pedidos concluídos.",
        "parameters": {"type": "object", "properties": {
            "categoria": {"type": "string", "description": "Categoria ou Todas"}
        }, "required": []}
    }},
    {"type": "function", "function": {
        "name": "cancellation_rate",
        "description": "Calcula a taxa de cancelamento sobre todos os pedidos.",
        "parameters": {"type": "object", "properties": {
            "categoria": {"type": "string", "description": "Categoria ou Todas"}
        }, "required": []}
    }}
]

def ask_data_agent(question, df):
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        raise ValueError("Configure OPENROUTER_API_KEY no arquivo .env.")

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key
    )
    functions = {
        "total_revenue": total_revenue,
        "total_orders": total_orders,
        "average_ticket": average_ticket,
        "unique_customers": unique_customers,
        "cancellation_rate": cancellation_rate,
    }
    messages = [
        {"role": "system", "content": (
            "Você é um analista de vendas. Responda em português. "
            "Para qualquer número sobre os dados, use as ferramentas disponíveis. "
            "Não invente nem estime métricas. Explique os resultados de forma objetiva."
        )},
        {"role": "user", "content": question}
    ]

    response = client.chat.completions.create(
        model=os.getenv("OPENROUTER_MODEL", "openrouter/free"),
        messages=messages,
        tools=TOOLS,
        tool_choice="auto"
    )
    message = response.choices[0].message
    if not message.tool_calls:
        return message.content or "Não consegui calcular essa informação."

    messages.append(message)
    for call in message.tool_calls:
        name = call.function.name
        if name not in functions:
            result = {"erro": "Ferramenta não disponível"}
        else:
            args = json.loads(call.function.arguments or "{}")
            result = functions[name](df, args.get("categoria"))
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "content": json.dumps(result, ensure_ascii=False)
        })

    final = client.chat.completions.create(
        model=os.getenv("OPENROUTER_MODEL", "openrouter/free"),
        messages=messages
    )
    return final.choices[0].message.content
