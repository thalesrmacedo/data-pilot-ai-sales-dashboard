# Data Pilot — Intelligent Sales Analytics

Aplicação de análise de vendas em Python com dashboard interativo e chat com agente de IA.

## Funcionalidades
- Indicadores de receita, pedidos concluídos, ticket médio e clientes únicos.
- Taxa de cancelamento.
- Filtro por categoria.
- Gráfico de receita mensal.
- Chat em português com chamada de ferramentas: o Python calcula as métricas e a IA apresenta as respostas.

## Como executar
1. Crie e ative um ambiente virtual.
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Copie `.env.example` para `.env` e informe sua chave do OpenRouter.
4. Execute:
   ```bash
   streamlit run app.py
   ```

## Dados
O arquivo original fica em `data/raw/sales.csv`. A versão tratada fica em `data/processed/sales_clean.csv`, usando `;` como separador e vírgula como separador decimal.

## Regras das métricas
- Receita, pedidos, ticket médio e clientes únicos consideram apenas pedidos concluídos.
- Taxa de cancelamento = pedidos cancelados / total de pedidos.
