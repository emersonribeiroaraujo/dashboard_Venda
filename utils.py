from dataset import df
import pandas as pd
import streamlit as st
import time

def format_number(value, prefix = ''):  #   Esta função para formatar os valores no visual, existe outros metodos mais simples.
    # A vantagem de criar uma função para formatar é porque podemos utilizar emotions personalizados e até mesmo animações.
    for unit in ['', 'K']:
        if value < 1000:
            return f'{prefix} {value:.2f} {unit}'
        value /= 1000
    return f'{prefix} {value:.2f} MM'

# 1- Dataframe Receita por Estado
df_rec_estado = df.groupby('Local da compra')[['Preço']].sum() # Neste ponto estou somando a coluna preço agrupando por Local da compra
df_rec_estado = df.drop_duplicates(subset='Local da compra')[['Local da compra', 'lat', 'lon']].merge(df_rec_estado, left_on='Local da compra', right_index=True).sort_values('Preço', ascending=False)
# Este segundo agrupamento é para utilizar o visual de mapa, mas existe outras formas de ser feito por estado e município

#print(df_rec_estado)

# 2 - Dataframe Receita Mensal                               # freq refere-se a frequencia da extração que nneste caso é mës
df_rec_mensal = df.set_index('Data da Compra').groupby(pd.Grouper(freq='ME'))['Preço'].sum().reset_index() # Neste ponto estou ogrupando a coluna de volor por data da compra
df_rec_mensal['Ano'] = df_rec_mensal['Data da Compra'].dt.year # Para referenciar a coluna desejada colocar entre [Colchetes], neste exemplo estou extraindo o Ano
df_rec_mensal['Mes'] = df_rec_mensal['Data da Compra'].dt.month_name() # Para referenciar a coluna desejada colocar entre [Colchetes], neste exemplo estou extraindo o nome do mës
# Muito importante lembrar que para conseguir extrair o dia, Mës ou ano, precisamos transformar a coluna em data, por este motivo que importamos a biblioteca `time`
# Obs dt.month_name() "dt" é da biblioteca [date time]
#print(df_rec_mensal)

# 3 - Dataframe Receita por Categoria
df_rec_categoria = df.groupby('Categoria do Produto')[['Preço']].sum().sort_values('Preço', ascending=False) # ascending = False é para ordenar do maior para o menor
#print(df_rec_categoria.head()) # Este comando head() permite exibir somente os  primeiros registros por padão, para alterar informe a quantidade de registro (?)

# 4 - Dataframe Vendedores
df_vendedores = pd.DataFrame(df.groupby('Vendedor')['Preço'].agg(['sum', 'count']))
#print(df_vendedores)

# Função para converter arquivo csv
@st.cache_data
def convert_csv(df):
    return df.to_csv(index=False).encode('utf-8')

def mensagem_sucesso():
    success = st.success(
        'Arquivo baixado com sucesso',
        icon="✅"
        )
    time.sleep(3)
    success.empty()