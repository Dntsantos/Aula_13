import pandas as pd

df = pd.read_excel('./aula02/vendas_roupas.xlsx')

print(df.head(10))

print('Maior quantidade de peças vendidas')

print(df['Unidades Vendidas'].sum())

print('Valor médio dos preços por unidade')

print(df['Preço por Unidade (R$)'].mean())

print('Maior valor')

print(df['Faturamento Total (R$)'].max())

print('Menor Valor')

print(df['Faturamento Total (R$)'].min())

print('Produtos com baixa satisfação')

satisfaçao_baixa = df[df['Satisfação'] == 'Baixo']

print(satisfaçao_baixa)

print(df['Preço por Unidade (R$)'].mean())
