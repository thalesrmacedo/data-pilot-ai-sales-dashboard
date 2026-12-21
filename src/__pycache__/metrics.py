import pandas as pd

def _filter_completed(df, categoria=None):
    data = df[df["status"] == "concluido"].copy()
    if categoria and categoria != "Todas":
        data = data[data["categoria"] == categoria]
    return data

def total_revenue(df, categoria=None):
    return float(_filter_completed(df, categoria)["receita"].sum())

def total_orders(df, categoria=None):
    return int(_filter_completed(df, categoria)["pedido_id"].nunique())

def average_ticket(df, categoria=None):
    data = _filter_completed(df, categoria)
    orders = data["pedido_id"].nunique()
    return float(data["receita"].sum() / orders) if orders else 0.0

def unique_customers(df, categoria=None):
    return int(_filter_completed(df, categoria)["cliente_id"].nunique())

def cancellation_rate(df, categoria=None):
    data = df.copy()
    if categoria and categoria != "Todas":
        data = data[data["categoria"] == categoria]
    total = data["pedido_id"].nunique()
    cancelled = data.loc[data["status"] == "cancelado", "pedido_id"].nunique()
    return float(cancelled / total * 100) if total else 0.0

def monthly_revenue(df, categoria=None):
    data = _filter_completed(df, categoria)
    if data.empty:
        return pd.DataFrame(columns=["mes", "receita"])
    data["mes"] = data["data"].dt.to_period("M").astype(str)
    return data.groupby("mes", as_index=False)["receita"].sum().sort_values("mes")
