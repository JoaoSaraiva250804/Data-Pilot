
import os
import json

import streamlit as st
import pandas as pd
import plotly.express as px

from dotenv import load_dotenv
from openai import OpenAI

from metrics import (
    calcular_receita_total,
    calcular_total_pedidos,
    calcular_ticket_medio,
    calcular_clientes_unicos,
    calcular_taxa_cancelamento,
    analisar_vendas_por_categoria,
    analisar_vendas_por_cidade
)


# ==========================================
# 1. CONFIGURAÇÕES INICIAIS
# ==========================================

st.set_page_config(
    page_title="Data Pilot",
    page_icon="📊",
    layout="wide"
)

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")


# ==========================================
# 2. CARREGAMENTO DOS DADOS
# ==========================================

@st.cache_data
def carregar_dados():

    df = pd.read_csv(
        "sales_clean.csv",
        sep=";",
        decimal=",",
        parse_dates=["data"]
    )

    return df


df = carregar_dados()


# ==========================================
# 3. CONFIGURAÇÃO DA OPENROUTER
# ==========================================

def criar_cliente():

    if not API_KEY:
        return None

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=API_KEY
    )


client = criar_cliente()


# ==========================================
# 4. DEFINIÇÃO DAS FERRAMENTAS
# ==========================================

ferramentas = [
    {
        "type": "function",
        "function": {
            "name": "calcular_receita_total",
            "description": "Calcula a receita total considerando apenas pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_total_pedidos",
            "description": "Retorna a quantidade de pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_ticket_medio",
            "description": "Calcula o ticket médio dos pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_clientes_unicos",
            "description": "Retorna a quantidade de clientes únicos com pedidos concluídos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calcular_taxa_cancelamento",
            "description": "Calcula a porcentagem de pedidos cancelados em relação ao total de pedidos válidos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "analisar_vendas_por_categoria",
            "description": "Analisa as vendas concluídas por categoria, mostrando receita total, quantidade de pedidos e quantidade vendida.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "analisar_vendas_por_cidade",
            "description": "Analisa as vendas concluídas por cidade, mostrando receita total, quantidade de pedidos e clientes únicos.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]


# ==========================================
# 5. MAPA DE FUNÇÕES PYTHON
# ==========================================

funcoes_disponiveis = {
    "calcular_receita_total": calcular_receita_total,
    "calcular_total_pedidos": calcular_total_pedidos,
    "calcular_ticket_medio": calcular_ticket_medio,
    "calcular_clientes_unicos": calcular_clientes_unicos,
    "calcular_taxa_cancelamento": calcular_taxa_cancelamento,
    "analisar_vendas_por_categoria": analisar_vendas_por_categoria,
    "analisar_vendas_por_cidade": analisar_vendas_por_cidade
}


# ==========================================
# 6. EXECUÇÃO DAS FERRAMENTAS
# ==========================================

def executar_funcao(nome_funcao):

    funcao = funcoes_disponiveis.get(nome_funcao)

    if funcao is None:
        return {
            "erro": "Função não encontrada."
        }

    resultado = funcao(df)

    return {
        "funcao": nome_funcao,
        "resultado": resultado
    }


# ==========================================
# 7. INSTRUÇÕES DO ASSISTENTE
# ==========================================

instrucoes_sistema = """
Você é o assistente inteligente Data Pilot,
especializado em análise de dados de vendas.

Responda sempre em português brasileiro.

Você possui ferramentas Python para consultar
métricas reais dos dados de vendas.

Utilize as ferramentas sempre que o usuário perguntar sobre:

- Receita total;
- Pedidos concluídos;
- Ticket médio;
- Clientes únicos;
- Taxa de cancelamento;
- Comparação de categorias;
- Desempenho de vendas por cidade.

Para perguntas sobre categorias, utilize
analisar_vendas_por_categoria.

Para perguntas sobre cidades, utilize
analisar_vendas_por_cidade.

Nunca invente valores ou resultados.
Utilize os resultados retornados pelas ferramentas.

Destaque os melhores resultados quando houver comparação.
Apresente valores monetários em reais.
Seja claro, objetivo e didático.

As análises por categoria e cidade consideram
somente pedidos concluídos.
"""


# ==========================================
# 8. COMUNICAÇÃO COM A IA E FUNCTION CALLING
# ==========================================

def conversar_com_ia(historico):

    mensagens = [
        {
            "role": "system",
            "content": instrucoes_sistema
        }
    ]

    # Envia somente role e content para a API.
    # Os dados dos gráficos ficam no histórico do Streamlit.
    mensagens.extend([
        {
            "role": mensagem["role"],
            "content": mensagem["content"]
        }
        for mensagem in historico
    ])

    for tentativa in range(5):

        resposta = client.chat.completions.create(
            model="openrouter/free",
            messages=mensagens,
            tools=ferramentas,
            tool_choice="auto"
        )

        mensagem = resposta.choices[0].message

        # Quando a IA terminar de consultar as ferramentas,
        # retorna a resposta final.
        if not mensagem.tool_calls:

            return {
                "texto": mensagem.content or (
                    "Não consegui gerar uma resposta."
                )
            }

        # Adiciona a solicitação de ferramentas feita pela IA.
        mensagens.append(
            mensagem.model_dump(exclude_none=True)
        )

        # Executa as ferramentas solicitadas.
        for chamada in mensagem.tool_calls:

            nome_funcao = chamada.function.name

            resultado = executar_funcao(nome_funcao)

            mensagens.append({
                "role": "tool",
                "tool_call_id": chamada.id,
                "content": json.dumps(
                    resultado,
                    ensure_ascii=False,
                    default=str
                )
            })

    return {
        "texto": (
            "Não foi possível concluir a análise "
            "porque o limite de chamadas de ferramentas foi atingido."
        )
    }


# ==========================================
# 9. FORMATAÇÃO DE MOEDA
# ==========================================

def formatar_moeda(valor):

    valor_formatado = f"{valor:,.2f}"

    valor_formatado = (
        valor_formatado
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    return f"R$ {valor_formatado}"


# ==========================================
# 10. IDENTIFICAÇÃO DOS DADOS DO GRÁFICO
# ==========================================

def identificar_dados_grafico(pergunta):

    pergunta = pergunta.lower()

    # Análise por cidade
    if any(palavra in pergunta for palavra in [
        "cidade",
        "cidades",
        "município",
        "municipio"
    ]):

        return {
            "tipo": "cidade",
            "dados": analisar_vendas_por_cidade(df)
        }

    # Análise por categoria
    if any(palavra in pergunta for palavra in [
        "categoria",
        "categorias"
    ]):

        return {
            "tipo": "categoria",
            "dados": analisar_vendas_por_categoria(df)
        }

    return None


# ==========================================
# 11. RENDERIZAÇÃO DOS GRÁFICOS
# ==========================================

def renderizar_grafico(dados_grafico):

    if not dados_grafico:
        return

    dados = dados_grafico["dados"]
    tipo = dados_grafico["tipo"]

    if not dados:
        st.info(
            "Não existem dados disponíveis para gerar o gráfico."
        )
        return

    df_grafico = pd.DataFrame(dados)

    if tipo == "cidade":

        coluna_x = "cidade"
        titulo = "Receita por cidade"
        nome_eixo = "Cidade"

    elif tipo == "categoria":

        coluna_x = "categoria"
        titulo = "Receita por categoria"
        nome_eixo = "Categoria"

    else:
        return

    # Ordena as barras da maior para a menor receita.
    df_grafico = df_grafico.sort_values(
        by="receita_total",
        ascending=False
    )

    fig = px.bar(
        df_grafico,
        x=coluna_x,
        y="receita_total",
        title=titulo,
        text_auto=".2f",
        labels={
            coluna_x: nome_eixo,
            "receita_total": "Receita (R$)"
        }
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title=nome_eixo,
        yaxis_title="Receita (R$)",
        xaxis_tickangle=-30
    )

    fig.update_traces(
        textposition="outside",
        hovertemplate=(
            nome_eixo + ": %{x}<br>"
            "Receita: R$ %{y:,.2f}"
            "<extra></extra>"
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ==========================================
# 12. NAVEGAÇÃO
# ==========================================

st.sidebar.title("Data Pilot")

pagina = st.sidebar.radio(
    "Navegação",
    ["Dashboard", "Chat com IA"]
)


# ==========================================
# 13. DASHBOARD
# ==========================================

if pagina == "Dashboard":

    st.title("📊 Data Pilot")

    st.subheader("Painel de análise de vendas")

    st.write(
        "Acompanhe os indicadores e o desempenho das vendas."
    )

    # Filtro por categoria
    categorias = ["Todas"] + sorted(
        df["categoria"].dropna().unique().tolist()
    )

    categoria = st.sidebar.selectbox(
        "Filtrar por categoria",
        categorias
    )

    if categoria == "Todas":

        df_filtrado = df.copy()

    else:

        df_filtrado = df[
            df["categoria"] == categoria
        ].copy()

    # Indicadores
    col1, col2, col3, col4 = st.columns(4)

    receita = calcular_receita_total(df_filtrado)
    pedidos = calcular_total_pedidos(df_filtrado)
    ticket = calcular_ticket_medio(df_filtrado)
    clientes = calcular_clientes_unicos(df_filtrado)

    col1.metric(
        "Receita total",
        formatar_moeda(receita)
    )

    col2.metric(
        "Pedidos concluídos",
        pedidos
    )

    col3.metric(
        "Ticket médio",
        formatar_moeda(ticket)
    )

    col4.metric(
        "Clientes únicos",
        clientes
    )

    st.divider()

    # Gráfico mensal
    st.subheader("Receita por mês")

    df_concluidos = df_filtrado[
        df_filtrado["status"] == "concluido"
    ].copy()

    if not df_concluidos.empty:

        df_concluidos["mes"] = (
            df_concluidos["data"]
            .dt.to_period("M")
            .astype(str)
        )

        receita_mensal = (
            df_concluidos
            .groupby("mes")["receita"]
            .sum()
            .reset_index()
        )

        fig = px.bar(
            receita_mensal,
            x="mes",
            y="receita",
            title="Receita mensal",
            labels={
                "mes": "Mês",
                "receita": "Receita (R$)"
            },
            text_auto=".2f"
        )

        fig.update_layout(
            template="plotly_white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "Não existem vendas concluídas nesta categoria."
        )

    st.divider()

    # Taxa de cancelamento
    st.subheader("Cancelamentos")

    taxa = calcular_taxa_cancelamento(df_filtrado)

    st.metric(
        "Taxa de cancelamento",
        f"{taxa:.2f}%"
    )

    st.divider()

    # Tabela de pedidos
    st.subheader("Dados dos pedidos")

    st.dataframe(
        df_filtrado,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# 14. CHAT COM IA
# ==========================================

elif pagina == "Chat com IA":

    st.title("🤖 Assistente Data Pilot")

    st.write(
        "Faça perguntas sobre os dados de vendas "
        "e receba respostas baseadas em métricas reais."
    )

    if not API_KEY:

        st.error(
            "API Key não encontrada. "
            "Verifique o arquivo .env."
        )

    else:

        # Inicializa o histórico da conversa.
        if "historico" not in st.session_state:

            st.session_state.historico = []

        # Botão para limpar a conversa.
        if st.button("Limpar conversa"):

            st.session_state.historico = []

            st.rerun()

        # Exibe as mensagens anteriores e seus gráficos.
        for mensagem in st.session_state.historico:

            with st.chat_message(mensagem["role"]):

                st.markdown(mensagem["content"])

                if mensagem["role"] == "assistant":

                    renderizar_grafico(
                        mensagem.get("dados_grafico")
                    )

        # Campo de entrada.
        pergunta = st.chat_input(
            "Ex.: Qual cidade teve o melhor desempenho em vendas? Mostre um gráfico comparativo."
        )

        if pergunta:

            # Salva a pergunta no histórico.
            st.session_state.historico.append({
                "role": "user",
                "content": pergunta
            })

            with st.chat_message("user"):

                st.markdown(pergunta)

            with st.chat_message("assistant"):

                with st.spinner("Analisando os dados..."):

                    try:

                        # Consulta a IA.
                        resposta = conversar_com_ia(
                            st.session_state.historico
                        )

                        # Identifica se a pergunta pede
                        # um gráfico por cidade ou categoria.
                        dados_grafico = identificar_dados_grafico(
                            pergunta
                        )

                        # Exibe a resposta textual.
                        st.markdown(resposta["texto"])

                        # Exibe o gráfico quando aplicável.
                        renderizar_grafico(dados_grafico)

                        # Salva a resposta e os dados do gráfico.
                        st.session_state.historico.append({
                            "role": "assistant",
                            "content": resposta["texto"],
                            "dados_grafico": dados_grafico
                        })

                    except Exception as erro:

                        st.error(
                            f"Não foi possível obter uma resposta: {erro}"
                        )
