import pandas as pd
import plotly.express as px
import streamlit as st 

st.set_page_config(page_title="Dashbord" , layout="wide")
st.title("Dashboard De Consultas Medicas")

df = pd.read_csv("consultas.csv",parse_dates=["dataconsulta"])
datasUnicas = sorted(df["dataconsulta"].dt.strftime("%Y-%m-%d").unique())

opcaoData = st.sidebar.selectbox("Selecione a data",options=["Todas"] + datasUnicas)

unidades = sorted(df["unidade"].unique())
opcaoUnidade = st.sidebar.selectbox("Selecione a unidade",options=["Todas"] + unidades)

opcoesFiltro = df.copy()
if opcaoData != "Todas":
    opcoesFiltro = opcoesFiltro[opcoesFiltro["dataconsulta"].dt.strftime("%Y-%m-%d") == opcaoData]

if opcaoUnidade != "Todas":
    opcoesFiltro = opcoesFiltro[opcoesFiltro["unidade"] == opcaoUnidade]
    
st.title("Painel De Consultas Medicas")
col1,col2 = st.columns(2)

consultasUnidade = opcoesFiltro.groupby("unidade").size().reset_index(name="Total")

graficoUnidade = px.bar(
    consultasUnidade,
    x = "unidade",
    y = "Total",
    color = "unidade",
    title = f"Numero de Consultas por Unidade ({opcaoData})",
    text ="Total"
)
graficoUnidade.update_layout(xaxis_title="Unidade",yaxis_title="Total De Consultas")
col1.plotly_chart(graficoUnidade, use_container_width=True)

consultasTipo = opcoesFiltro.groupby("tipoconsulta").size().reset_index(name="Total")

graficoTipo = px.pie(
    consultasTipo,
    names = "tipoconsulta",
    values = "Total",
    color = "tipoconsulta",
    title = f"Consulta por especialidade",
    hole=0.4
)


col2.plotly_chart(graficoTipo, use_container_width=True)

consultasFaturamento = opcoesFiltro.groupby("unidade")["retornodaconsulta"].mean().reset_index(name="Media Da Consulta")

graficoFaturamento = px.bar(
    consultasFaturamento,
    x = "unidade",
    y = "Media Da Consulta",
    color = "unidade",
    title = f"Numero Da Media Da Consulta Por Unidade ({opcaoData})",
    text ="Media Da Consulta"
)

graficoUnidade.update_layout(xaxis_title="Unidade",yaxis_title="Media Do Faturamento")
col1.plotly_chart(graficoUnidade, use_container_width=True)


st.subheader(f"Registros : {opcaoUnidade}")
st.dataframe(opcoesFiltro, use_container_width=True)

# Grafico De Pizza 
