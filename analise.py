import pandas as pd
import matplotlib.pyplot as plt

#carregar os dados
df = pd.read_csv('vendas.csv', delimiter=',')

#exibir as primeiras linhas do dataframe
print(df.to_string())

df.drop_duplicates(inplace=True) #remover linhas duplicadas

print(df.columns) #exibir as colunas do dataframe

median = df['Quantidade'].median() #calcular a mediana da coluna 'Quantidade'

#Para substituir os valores NaN por 0 na coluna 'Quantidade' (Nan é um valor vazio)
df['Quantidade'] = df['Quantidade'].fillna(median)

#mudar data para o formato datetime
df['data'] = pd.to_datetime(df['data'])
