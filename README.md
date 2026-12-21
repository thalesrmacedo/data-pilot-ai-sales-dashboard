# Data Pilot - Intelligent Sales Analytics

Dashboard interativo de vendas desenvolvido em Python, integrado a um agente de Inteligência Artificial que permite consultar métricas e indicadores utilizando linguagem natural.

O projeto combina análise de dados, visualização interativa e integração com LLMs por meio do OpenRouter.

## Objetivo

Desenvolver uma aplicação capaz de transformar dados de vendas em informações acessíveis, permitindo tanto a visualização de indicadores em um dashboard quanto consultas realizadas diretamente a um agente de IA.

## Funcionalidades

### Dashboard de vendas
- Receita total de vendas concluídas.
- Quantidade de pedidos concluídos.
- Ticket médio.
- Clientes únicos.
- Taxa de cancelamento.
- Filtro interativo por categoria.
- Gráfico de receita mensal.

### Agente de IA
- Consultas em linguagem natural (português).
- Integração com modelos de linguagem via OpenRouter.
- Function Calling para seleção automática de ferramentas.
- Execução de funções Python para obtenção das métricas.
- Respostas baseadas nos resultados calculados pelo código.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Desenvolvimento e processamento dos dados |
| Pandas | Limpeza e manipulação dos dados |
| Streamlit | Interface e dashboard |
| Plotly | Visualização de dados |
| OpenRouter | Integração com modelos de IA |
| OpenAI SDK | Comunicação com a API e chamadas de ferramentas |
| Python-dotenv | Gerenciamento de variáveis de ambiente |

## Arquitetura do projeto

O projeto foi organizado em camadas, separando o processamento dos dados, o cálculo das métricas, a interface e a integração com o agente de IA.

```text
data-pilot-ai-sales-dashboard/
│
├── data/
│   ├── raw/
│   │   └── sales.csv
│   └── processed/
│       └── sales_clean.csv
│
├── src/
│   ├── data.py
│   ├── metrics.py
│   └── agent.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Como funciona o agente de IA?

A aplicação utiliza o conceito de Function Calling para conectar o modelo de linguagem às funções Python responsáveis pelos cálculos.

O fluxo funciona da seguinte maneira:

1. O usuário envia uma pergunta em linguagem natural.
2. O modelo interpreta a solicitação e seleciona a ferramenta adequada.
3. A aplicação executa a função Python correspondente.
4. O resultado calculado é enviado de volta ao modelo.
5. A IA apresenta uma resposta em linguagem natural.

**Princípio fundamental:** o Python é responsável pelos cálculos; a IA interpreta as perguntas e comunica os resultados. Dessa forma, as métricas não dependem de estimativas geradas pelo modelo.

## Regras de negócio

As métricas seguem critérios específicos:

- Receita total: soma da receita dos pedidos concluídos.
- Pedidos: quantidade de pedidos concluídos.
- Ticket médio: receita total dividida pela quantidade de pedidos concluídos.
- Clientes únicos: quantidade de clientes com pedidos concluídos.
- Taxa de cancelamento: proporção de pedidos cancelados em relação ao total de pedidos.

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/thalesrmacedo/data-pilot-ai-sales-dashboard.git
cd data-pilot-ai-sales-dashboard
```

### 2. Criar ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

Windows:

```bash
.venv\Scripts\activate
```

### 4. Instalar dependências

```bash
pip install -r requirements.txt
```

### 5. Configurar a API

Crie uma cópia do arquivo `.env.example`, renomeie para `.env` e informe sua chave de API do OpenRouter:

```env
OPENROUTER_API_KEY=sua_chave_aqui
OPENROUTER_MODEL=openrouter/free
```

### 6. Executar a aplicação

```bash
streamlit run app.py
```

A aplicação estará disponível em `http://localhost:8501`.

## Segurança

A chave de API deve ser armazenada exclusivamente no arquivo `.env`, que não deve ser enviado ao repositório. O arquivo `.gitignore` está configurado para evitar sua publicação.

## Dados
O arquivo original fica em `data/raw/sales.csv`. A versão tratada fica em `data/processed/sales_clean.csv`, usando `;` como separador e vírgula como separador decimal.

## Regras das métricas
- Receita, pedidos, ticket médio e clientes únicos consideram apenas pedidos concluídos.
- Taxa de cancelamento = pedidos cancelados / total de pedidos.

## Ideias para Evoluir

| Melhoria | Descrição | Status |
|---|---|---|
| Classificador por margem | Adicionar um gráfico de ranking das cidades com maior receita, permitindo identificar diferenças de desempenho entre localidades. | 🔄 Em andamento |
| Consultas com filtros temporais | Aampliar as ferramentas do agente de IA para permitir perguntas sobre períodos específicos, como "Qual foi a receita no primeiro trimestre?" ou "Quais foram os meses com maior faturamento?" | 🔄 Em andamento |
