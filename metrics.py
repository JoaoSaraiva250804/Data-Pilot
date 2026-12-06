
# ==========================================
# 1. MÉTRICAS GERAIS
# ==========================================

def calcular_receita_total(df):
    df_concluidos = df[df["status"] == "concluido"]
    return float(df_concluidos["receita"].sum())


def calcular_total_pedidos(df):
    df_concluidos = df[df["status"] == "concluido"]
    return int(len(df_concluidos))


def calcular_ticket_medio(df):
    df_concluidos = df[df["status"] == "concluido"]

    if df_concluidos.empty:
        return 0.0

    receita_total = df_concluidos["receita"].sum()
    total_pedidos = len(df_concluidos)

    return float(receita_total / total_pedidos)


def calcular_clientes_unicos(df):
    df_concluidos = df[df["status"] == "concluido"]
    return int(df_concluidos["cliente_id"].nunique())


def calcular_taxa_cancelamento(df):
    total_pedidos = len(df)

    if total_pedidos == 0:
        return 0.0

    total_cancelados = len(
        df[df["status"] == "cancelado"]
    )

    return float((total_cancelados / total_pedidos) * 100)


# ==========================================
# 2. ANÁLISE DE VENDAS POR CATEGORIA
# ==========================================

def analisar_vendas_por_categoria(df):

    df_concluidos = df[
        df["status"] == "concluido"
    ]

    resultado = (
        df_concluidos
        .groupby("categoria")
        .agg(
            receita_total=("receita", "sum"),
            total_pedidos=("pedido_id", "count"),
            quantidade_vendida=("quantidade", "sum")
        )
        .sort_values(
            by="receita_total",
            ascending=False
        )
        .reset_index()
    )

    return resultado.to_dict(orient="records")


# ==========================================
# 3. ANÁLISE DE VENDAS POR CIDADE
# ==========================================

def analisar_vendas_por_cidade(df):

    df_concluidos = df[
        df["status"] == "concluido"
    ]

    resultado = (
        df_concluidos
        .groupby("cidade")
        .agg(
            receita_total=("receita", "sum"),
            total_pedidos=("pedido_id", "count"),
            clientes_unicos=("cliente_id", "nunique")
        )
        .sort_values(
            by="receita_total",
            ascending=False
        )
        .reset_index()
    )

    return resultado.to_dict(orient="records")
