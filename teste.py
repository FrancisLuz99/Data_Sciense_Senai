import pandas as pd
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_csv('./vendas.csv', delimiter=',')
df = df.drop_duplicates()
df.isnull().sum()


#df_head = df.head()      # Mostra as primeiras linhas
#df_info = df.info()      # Mostra tipos de dados e valores nulos
#est_ini = df.describe(include='all')  # Estatísticas iniciais

df['Preço'] = df['Preço'].fillna(df['Preço'].median()) # Preenche valores nulos com a mediana
df['Quantidade'] = df['Quantidade'].fillna(df['Quantidade'].median()) # Preenche valores nulos com a mediana
df['Categoria'] = df['Categoria'].fillna('Desconhecido') # Preenche valores nulos com 'Desconhecido'
df = df[df['Quantidade'] <= 100] # Remove outliers
df['Receita'] = df['Preço'] * df['Quantidade'] # Cria nova coluna 'Receita'
receita_categoria = df.groupby('Categoria')['Receita'].sum() # Agrupa por categoria e soma a receita
receita_cliente = df.groupby('Cliente')['Receita'].sum()

media = df['Receita'].mean()
mediana = df['Receita'].median()
desvio_padrao = df['Receita'].std()

# Visualizações
plt.bar(receita_categoria.index, receita_categoria.values)
plt.title("Receita por Categoria")
plt.xlabel("Categoria")
plt.ylabel("Receita")
plt.show()

# Gráfico de pizza para os 5 principais clientes
top_clientes = receita_cliente.sort_values(ascending=False).head(5)
plt.pie(top_clientes, labels=top_clientes.index, autopct='%1.1f%%')
plt.title("Top 5 Clientes por Receita")
plt.show()

# Histograma de preços
sns.histplot(df['Preço'], kde=True)
plt.title("Distribuição de Preços")
plt.show()

# Boxplot de Quantidade
sns.boxplot(x=df['Quantidade'])
plt.title("Boxplot de Quantidade")
plt.show()


print(df)