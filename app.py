import streamlit as st
import plotly.express as px
from dotenv import load_dotenv
from src.data import load_sales
from src.metrics import (
    total_revenue, total_orders, average_ticket,
    unique_customers, cancellation_rate, monthly_revenue
)
from src.agent import ask_data_agent

load_dotenv()
st.set_page_config(page_title="Data Pilot", page_icon="📊", layout="wide")

@st.cache_data
def get_data():
    return load_sales()

df = get_data()
st.title("📊 Data Pilot")
st.caption("Painel inteligente de vendas com análise de dados e agente de IA.")

menu = st.sidebar.radio("Navegação", ["Painel de vendas", "Converse com os dados"])

if menu == "Painel de vendas":
    st.header("Visão geral")
    categories = ["Todas"] + sorted(df["categoria"].dropna().unique().tolist())
    category = st.selectbox("Filtrar por categoria", categories)

    revenue = total_revenue(df, category)
    orders = total_orders(df, category)
    ticket = average_ticket(df, category)
    customers = unique_customers(df, category)
    rate = cancellation_rate(df, category)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Receita total", f"R$ {revenue:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    c2.metric("Pedidos concluídos", f"{orders:,}".replace(",", "."))
    c3.metric("Ticket médio", f"R$ {ticket:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    c4.metric("Clientes únicos", f"{customers:,}".replace(",", "."))

    st.metric("Taxa de cancelamento", f"{rate:.2f}%".replace(".", ","))
    monthly = monthly_revenue(df, category)
    st.subheader("Receita por mês")
    if monthly.empty:
        st.info("Não há vendas concluídas para esse filtro.")
    else:
        fig = px.bar(monthly, x="mes", y="receita", labels={
            "mes": "Mês", "receita": "Receita (R$)"
        }, text_auto=".2s")
        fig.update_layout(xaxis_title="", yaxis_title="Receita (R$)")
        st.plotly_chart(fig, use_container_width=True)

else:
    st.header("Converse com seus dados")
    st.write("Faça perguntas sobre receita, pedidos, ticket médio, clientes e cancelamentos.")
    if "chat" not in st.session_state:
        st.session_state.chat = []
    for item in st.session_state.chat:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])

    question = st.chat_input("Ex.: Qual foi a receita total?")
    if question:
        st.session_state.chat.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)
        with st.chat_message("assistant"):
            try:
                answer = ask_data_agent(question, df)
            except Exception as exc:
                answer = f"Não consegui consultar o agente: {exc}"
            st.markdown(answer)
        st.session_state.chat.append({"role": "assistant", "content": answer})
