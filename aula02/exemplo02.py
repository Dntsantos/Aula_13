import pandas as pd
# *instalar openpyxl*

df = pd.read_excel('./aula02/vendas_eletronicos.xlsx')

print(df.head(20))

print('Maior valor')

print(df['Faturamento Total (R$)'].max()) # maior

print('Menor Valor')

print(df['Faturamento Total (R$)'].min()) # menor valor

print('Valor Total')

print(df['Faturamento Total (R$)'].sum()) # Totaliza a serie

print('Media')

print(df['Faturamento Total (R$)'].mean()) # media dos valores


#Filtrando os valores acima da media
media =df ['Faturamento Total (R$)'].mean()
print(df[df['Faturamento Total (R$)'] > media]  )