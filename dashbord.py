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

graficoTipo = px.bar(
    consultasTipo,
    x = "Total",
    y = "tipoconsulta",
    color = "tipoconsulta",
    title = f"Consulta por especialidade",
    text ="Total"
)


graficoTipo.update_layout(xaxis_title="Total Consultas",yaxis_title="Tipo Consultas")
col2.plotly_chart(graficoTipo, use_container_width=True)

st.subheader(f"Registros : {opcaoUnidade}")
st.dataframe(opcoesFiltro, use_container_width=True)
