import json
import pandas as pd

# Para carregar um arquivo, defina o caminho do arquivo e carregue dentro de um DataFrema, neste caso estou utilizando o Pandas
# Por padrào o pandas consegue identificar os tipos de valores de cada coluna, isso quando não contenha strings e valores misturados
# Para definir qualquer campo de forma a nnão teer erro, especifique a coluna e o tipo de dados
# Pasta dos arquivos
Pasta = "dados/" 
# Arquivos
ArquivoCopa = "fCopaBase.xlsx"
ArquivoVendas = "vendas.json"
ArquivoDescarte = "fDescarte2025.xlsx"
ArquivoCategoria = "Categoria_Copa.xlsx"
ArquivoOutrosCMV = "fOutrosCMV.xlsx"
ArquivoProducao = "fVolumeProducao2025.xlsx"


# Função para carregar e tratar arquivos Excel
def carregar_excel(arquivo):
    dfTr = pd.read_excel(Pasta + arquivo)

    # Identificar colunas com tipos misturados
    for coluna in dfTr.select_dtypes(include=["object"]).columns:
        tipos = dfTr[coluna].dropna().map(type).unique()

        if len(tipos) > 1:
            dfTr[coluna] = dfTr[coluna].astype("string")

    return dfTr


# Carregamento dos datasets
df_Copa = carregar_excel(ArquivoCopa)
df_Descarte = carregar_excel(ArquivoDescarte)
df_Producao = carregar_excel(ArquivoProducao)
df_OutrosCMV = carregar_excel(ArquivoOutrosCMV)
df_Categoria = carregar_excel(ArquivoCategoria)

# Open é uma função da biblioteca json
file = open(Pasta + ArquivoVendas)
data = json.load(file)

# print(data)

# Para transformar o arquivo json em um dataFreme
df = pd.DataFrame.from_dict(data)

# print(df)

df['Data da Compra'] = pd.to_datetime(df['Data da Compra'], format='%d/%m/%Y')

file.close()