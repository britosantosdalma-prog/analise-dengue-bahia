# Script de inspeção, utilizando pandas (importar, organizar e analisar a tabela de dados)

import pandas as pd

caminho = "dados/brutos/DENGBR19.csv"

total_bahia = 0

for parte in pd.read_csv(
    caminho,
    sep=",",
    encoding="latin1",
    usecols=["SG_UF"],
    chunksize=100_000
):

    total_bahia += (parte["SG_UF"] == 29).sum()

print("Registros de residentes na Bahia:")
print(total_bahia)
