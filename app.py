import streamlit as st
import plotly.express as px
from dataset import df, df_Copa, df_Producao, df_Descarte, df_Categoria, df_OutrosCMV
from utils import format_number
from graficos import grafico_map_estado, grafico_rec_mensal, grafico_rec_estado, grafico_rec_categoria, grafico_rec_vendedores, grafico_vendas_vendedores

st.set_page_config(layout='wide') #Definindo o Layout da pagina
st.title("Dashboard de Vendas :shopping_trolley:") # Titulo da pagina

st.sidebar.title('Filtro de Vendedores') #Definindo os filtross de vendedores

filtro_vendedor = st.sidebar.multiselect(
    'Vendedores', # Label que será mostrado no sidebar
    df['Vendedor'].unique(), # Utilizando uma coluna como filtro
)

if filtro_vendedor:
    df = df[df['Vendedor'].isin(filtro_vendedor)]

filtro_origem = st.sidebar.multiselect(
    "Origem",
    df_Copa["Origem"].unique(),
)

if filtro_origem:
    df_Copa = df_Copa[df_Copa["Origem"].isin(filtro_origem)]
    
filtro_Agrupador_Custo = st.sidebar.multiselect(
    "Agrupador de Custos",
    df_Categoria["Agrupador Custos"].unique(),
)

if filtro_Agrupador_Custo:
    df_Categoria = df_Categoria[df_Categoria["Agrupador Custos"].isin(filtro_Agrupador_Custo)]

Dataset, Receita, Vendedores, Copa, Descarte, OutrosCMV, Producao, Categoria = st.tabs(['Dataset', 'Receita', 'Vendedores', 'COPA', 'Descarte', 'Outros CMV', 'Volume de Produção', 'Categoria'])
with Dataset: # Dataset with significa enquanto estiver na aba do scopo
    st.dataframe(df) # df ;e o DataFreme do pandas que foi definido em Utils, pode ser definido varios Dataset
with Receita: # Receita
    coluna1, coluna2 = st.columns(2)
    with coluna1: # Nesta coluna estou definindo duas iformações, o valor da receita total e abaixo o grafico de mapa
        #Este é um ponto muito interessante, posso colocar quantas informações que eu quizer uma emaixo da outra
        #Mas é preciso ter cuidado com o laayout não ficar desproporcional
        st.metric('Receita Total', format_number(df['Preço'].sum(), 'R$'))
        st.plotly_chart(grafico_map_estado, width='content')
        st.plotly_chart(grafico_rec_estado, width='content'), 
    with coluna2:
        st.metric('Quantidade de Vendas', format_number(df.shape[0]))
        st.plotly_chart(grafico_rec_mensal, width='content')
        st.plotly_chart(grafico_rec_categoria, width='content')
with Vendedores: # Vendedores
    coluna1, coluna2 = st.columns(2)
    with coluna1:
        st.plotly_chart(grafico_rec_vendedores)
    with coluna2:
        st.plotly_chart(grafico_vendas_vendedores)
        
with Copa: # COPA
    st.dataframe(df_Copa)
    
with Descarte: # Descarte
    st.dataframe(df_Descarte)
    
with OutrosCMV: # Outros CMV
    st.dataframe(df_OutrosCMV)
    
with Producao: # Volume de Produção'
    st.dataframe(df_Producao)

with Categoria: # Categoria
    st.dataframe(df_Categoria)