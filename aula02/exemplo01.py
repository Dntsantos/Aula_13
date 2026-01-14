import pandas as pd

data = {
    'Nome': ['Maria', 'Joao', 'Isabela'],
    'Idade': [20, 42, 39], 
    'Genero': ['F', 'M', 'F'],
    'Altura': [1.65, 1.74, 1.8]

}

print(data)

df = pd.DataFrame(data)
print(df)

print(df['Nome'])
print(df['Idade'])
print(df['Altura'])