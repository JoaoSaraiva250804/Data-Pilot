# Data Pilot 📊

**Análise Inteligente de Dados com Agentes de IA**

O Data Pilot é uma aplicação de análise de dados de vendas desenvolvida em Python, que combina visualização de dados, métricas de negócio e Inteligência Artificial para facilitar a interpretação de informações e apoiar a tomada de decisões.

A aplicação utiliza um dashboard interativo e um assistente de IA capaz de consultar os dados por meio de ferramentas Python (Function Calling), fornecendo respostas baseadas nos resultados reais das análises.

## 🎯 Objetivo

Desenvolver uma solução que transforme dados de vendas em informações relevantes, permitindo acompanhar indicadores, identificar tendências e realizar consultas em linguagem natural.

## 🚀 Funcionalidades

### 1. Preparação dos dados
- Leitura de arquivos CSV com Pandas.
- Padronização de colunas e valores textuais.
- Tratamento de datas inválidas.
- Remoção de registros duplicados.
- Cálculo da receita por pedido.
- Exportação da base tratada para um novo CSV.

### 2. Métricas de vendas
- Receita total.
- Quantidade de pedidos concluídos.
- Ticket médio.
- Clientes únicos.
- Taxa de cancelamento.

### 3. Dashboard interativo
- Indicadores apresentados em cards.
- Filtro de vendas por categoria.
- Gráfico de receita mensal.
- Visualização dos dados dos pedidos.
- Indicador de taxa de cancelamento.

### 4. Assistente de IA
- Conversação em linguagem natural.
- Integração com a API da OpenRouter.
- Utilização de Function Calling.
- Consulta de métricas por ferramentas Python.
- Análise de vendas por categoria e cidade.
- Geração de gráficos comparativos no chat.
- Histórico de conversas e opção para limpar o chat.

## 🛠️ Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Pandas | Manipulação e análise de dados |
| Streamlit | Construção da interface |
| Plotly | Visualização de dados |
| OpenRouter | Integração com modelos de IA |
| OpenAI Python SDK | Comunicação com a API |
| python-dotenv | Gerenciamento de variáveis de ambiente |

## 📁 Estrutura do projeto

```text
Data-Pilot/
│
├── app.py
├── metrics.py
├── sales.csv
├── sales_clean.csv
├── test_openrouter.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone URL_DO_REPOSITORIO
```

Entre na pasta:

```bash
cd Data-Pilot
```

### 2. Crie um ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Configure a API Key

Crie um arquivo chamado `.env` na raiz do projeto.

Adicione sua chave da OpenRouter:

```env
OPENROUTER_API_KEY=sua_api_key_aqui
```

A chave pode ser obtida em:

https://openrouter.ai/keys

**Importante:** não compartilhe sua chave de API nem publique o arquivo `.env`.

### 5. Execute a aplicação

```bash
python -m streamlit run app.py
```

A aplicação será disponibilizada localmente pelo Streamlit.

## 🤖 Funcionamento do assistente inteligente

O assistente utiliza Function Calling para solicitar a execução de funções Python de acordo com a pergunta realizada pelo usuário.

Entre as ferramentas disponíveis estão:

- `calcular_receita_total`
- `calcular_total_pedidos`
- `calcular_ticket_medio`
- `calcular_clientes_unicos`
- `calcular_taxa_cancelamento`
- `analisar_vendas_por_categoria`
- `analisar_vendas_por_cidade`

Dessa forma, os resultados das análises são calculados pelo Python, enquanto a IA interpreta os resultados e apresenta as respostas em linguagem natural.

## 📈 Visualizações

O projeto utiliza Plotly para apresentar gráficos interativos, incluindo:

- Receita mensal no dashboard.
- Receita por cidade no chat.
- Receita por categoria no chat.

## 🔐 Segurança

- A chave da API é armazenada em variável de ambiente.
- O arquivo `.env` não deve ser versionado.
- O arquivo `.env.example` apresenta apenas o formato necessário para configuração.

## 👨‍💻 Autor

Desenvolvido como projeto de estudo e prática de análise de dados, Python e Inteligência Artificial.

---

**Data Pilot | Análise Inteligente de Dados com Agentes de IA**