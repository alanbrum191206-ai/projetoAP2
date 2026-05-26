import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st
from pathlib import Path

import estatistica as est


BASE_DIR = Path(__file__).parent
PLANILHA = BASE_DIR / "planilhao.xlsx"

st.set_page_config(
    page_title="Dashboard da Construção Civil",
    page_icon=":bar_chart:",
    layout="wide",
)


INDICADORES = [
    "preco",
    "upside",
    "roc",
    "roe",
    "roic",
    "p_vp",
    "p_l",
    "p_ebit",
    "ev_ebitda",
    "enterprise_value",
    "earning_yield",
    "margem_bruta",
    "margem_ebit",
    "margem_liquida",
    "endividamento",
    "dividend_yield",
    "volume",
]


@st.cache_data
def carregar_dados():
    df = pd.read_excel(PLANILHA, sheet_name="Sheet1")
    df["data_base"] = pd.to_datetime(df["data_base"])
    return df


def valores_validos(df, coluna):
    return [float(v) for v in df[coluna].dropna().tolist()]


def media_coluna(df, coluna):
    valores = valores_validos(df, coluna)
    return est.media(valores) if valores else 0


def mediana_coluna(df, coluna):
    valores = valores_validos(df, coluna)
    return est.mediana(valores) if valores else 0


def desvio_coluna(df, coluna):
    valores = valores_validos(df, coluna)
    return est.desvio_padrao(valores) if valores else 0


def correlacao_colunas(df, coluna_x, coluna_y):
    pares = df[[coluna_x, coluna_y]].dropna()
    x = [float(v) for v in pares[coluna_x].tolist()]
    y = [float(v) for v in pares[coluna_y].tolist()]
    if len(x) < 2 or desvio_coluna(pares, coluna_x) == 0 or desvio_coluna(pares, coluna_y) == 0:
        return 0
    return est.correlacao(x, y)


def grafico_barras_setores(df):
    fig, ax = plt.subplots(figsize=(12, 6))
    ordem = df["setor"].value_counts().index
    sns.countplot(data=df, y="setor", hue="setor", order=ordem, palette="tab10", legend=False, ax=ax)
    ax.set_title("Quantidade de empresas por setor")
    ax.set_xlabel("Numero de empresas")
    ax.set_ylabel("Setor")
    st.pyplot(fig)


def grafico_pizza_setores(df):
    fig, ax = plt.subplots(figsize=(9, 7))
    setores = df["setor"].value_counts()
    ax.pie(setores, labels=setores.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("Participacao dos setores na base")
    st.pyplot(fig)


def tabela_estatisticas(df, indicadores):
    linhas = []
    for indicador in indicadores:
        valores = valores_validos(df, indicador)
        if not valores:
            continue
        linhas.append(
            {
                "indicador": indicador,
                "media": est.media(valores),
                "mediana": est.mediana(valores),
                "desvio_padrao": est.desvio_padrao(valores),
                "minimo": min(valores),
                "maximo": max(valores),
            }
        )
    return pd.DataFrame(linhas)


df = carregar_dados()

st.title("Dashboard da Construcao Civil")
st.caption("Analise exploratoria do planilhao com foco em empresas do setor de construcao.")

setores = sorted(df["setor"].dropna().unique())
setores_padrao = ["construção"] if "construção" in setores else setores

with st.sidebar:
    st.header("Filtros")
    setores_escolhidos = st.multiselect("Setores", setores, default=setores_padrao)
    indicadores_escolhidos = st.multiselect(
        "Indicadores para estatistica",
        INDICADORES,
        default=["preco", "roe", "p_l", "p_vp", "endividamento", "dividend_yield"],
    )

df_filtrado = df[df["setor"].isin(setores_escolhidos)] if setores_escolhidos else df.copy()
df_construcao = df[df["setor"] == "construção"].copy()

menu = st.tabs(
    [
        "Visao geral",
        "Tabela",
        "Barras",
        "Pizza",
        "Construcao civil",
        "Correlacao",
    ]
)

with menu[0]:
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Empresas filtradas", len(df_filtrado))
    col2.metric("Setores na base", df["setor"].nunique())
    col3.metric("Empresas de construcao", len(df_construcao))
    col4.metric("Data-base", df["data_base"].max().strftime("%d/%m/%Y"))

    st.subheader("Resumo estatistico dos indicadores")
    resumo = tabela_estatisticas(df_filtrado, indicadores_escolhidos)
    st.dataframe(resumo, width="stretch")

with menu[1]:
    st.subheader("Base filtrada")
    st.dataframe(df_filtrado, width="stretch")

with menu[2]:
    st.subheader("Grafico de barras por setor")
    grafico_barras_setores(df)

with menu[3]:
    st.subheader("Grafico de pizza por setor")
    grafico_pizza_setores(df)

with menu[4]:
    st.subheader("Analise do setor de construcao civil")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Preco medio", f"{media_coluna(df_construcao, 'preco'):.2f}")
    col2.metric("ROE medio", f"{media_coluna(df_construcao, 'roe'):.2%}")
    col3.metric("P/L mediano", f"{mediana_coluna(df_construcao, 'p_l'):.2f}")
    col4.metric("Dividend yield medio", f"{media_coluna(df_construcao, 'dividend_yield'):.2%}")

    col_a, col_b = st.columns(2)
    with col_a:
        st.markdown("**Top empresas por ROE**")
        top_roe = df_construcao.sort_values("roe", ascending=False)[
            ["ticker", "preco", "roe", "p_l", "p_vp", "endividamento", "dividend_yield"]
        ].head(10)
        st.dataframe(top_roe, width="stretch")

    with col_b:
        st.markdown("**Empresas com maior dividend yield**")
        top_dy = df_construcao.sort_values("dividend_yield", ascending=False)[
            ["ticker", "preco", "roe", "p_l", "p_vp", "endividamento", "dividend_yield"]
        ].head(10)
        st.dataframe(top_dy, width="stretch")

    fig, ax = plt.subplots(figsize=(12, 6))
    ranking = df_construcao.sort_values("roe", ascending=False).head(12)
    sns.barplot(data=ranking, x="ticker", y="roe", hue="ticker", palette="crest", legend=False, ax=ax)
    ax.set_title("ROE das principais empresas de construcao")
    ax.set_xlabel("Ticker")
    ax.set_ylabel("ROE")
    ax.tick_params(axis="x", rotation=45)
    st.pyplot(fig)

with menu[5]:
    st.subheader("Correlacao entre indicadores")
    col1, col2 = st.columns(2)
    with col1:
        eixo_x = st.selectbox("Indicador X", INDICADORES, index=INDICADORES.index("roe"))
    with col2:
        eixo_y = st.selectbox(
            "Indicador Y",
            INDICADORES,
            index=INDICADORES.index("dividend_yield"),
        )

    correlacao = correlacao_colunas(df_filtrado, eixo_x, eixo_y)
    st.metric("Correlacao", f"{correlacao:.4f}")

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.scatterplot(data=df_filtrado, x=eixo_x, y=eixo_y, hue="setor", ax=ax)
    ax.set_title(f"{eixo_x} x {eixo_y}")
    ax.set_xlabel(eixo_x)
    ax.set_ylabel(eixo_y)
    st.pyplot(fig)
