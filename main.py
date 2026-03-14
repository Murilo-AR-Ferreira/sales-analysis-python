#Análise vendas
"""
1- Qual foi o faturamento total?
2- Qual produto vendeu mais ?
3- Qual cidade mais faturou ?
4- Qual o ticket médio das vendas ?
5- Qual produto é o mais caro e qual o mais barato?
"""

import pandas as pd
import plotly.express as px

#Ler o dataset
df = pd.read_csv("vendas.csv")
df.head()

print(df)

#Criar coluna de faturamento
df["Faturamento"] = df["Quantidade"] * df["Preco"]
print(f"O faturamento total foi de: R${df['Faturamento'].sum():.2f}!")

# Produto que mais vendeu
mais_vendeu = df.groupby('Produto')['Quantidade'].sum().sort_values(ascending=False)

print("Tabela de produtos vendidos:")
print(mais_vendeu)

print(f"Produto que mais vendeu: {mais_vendeu.idxmax()}")

#Cidade mais faturou
cidade_faturamento = df.groupby('Cidade')['Faturamento'].sum().sort_values(ascending=False)
print(f"Cidade que mais faturou: {cidade_faturamento.idxmax()}, com um faturamento de R${cidade_faturamento['São Paulo']:.2f}")

#Ticket médio
ticket_medio = df["Faturamento"].mean()
print(f"O ticket médio das vendas é: R${ticket_medio:.2f}")

#+caro+barato
mais_caro = df.loc[df["Preco"].idxmax()]
mais_barato = df.loc[df["Preco"].idxmin()]

print(f"Produto mais caro: {mais_caro['Produto']} - R${mais_caro['Preco']}")
print(f"Produto mais barato: {mais_barato['Produto']} - R${mais_barato['Preco']}")