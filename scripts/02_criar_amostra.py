
from pathlib import Path
import pandas as pd
import random

# Identificar a pasta principal do projeto
pasta_projeto = Path(__file__).resolve().parent.parent

# Caminho do arquivo original
caminho = pasta_projeto / "dados" / "brutos" / "DENGBR19.csv"

# Configurações da amostragem
TAMANHO_AMOSTRA = 10_000
SEMENTE = 42

# Colunas que serão utilizadas na análise
colunas = [
    "DT_NOTIFIC",
    "DT_SIN_PRI",
    "SG_UF",
    "ID_MN_RESI",
    "CS_SEXO",
    "NU_IDADE_N"
]

# Inicializar o gerador de números aleatórios
gerador = random.Random(SEMENTE)

# Reservatório que armazenará os registros sorteados
amostra = []

# Contador de registros elegíveis encontrados
contador = 0

# Leitura do arquivo em blocos
for parte in pd.read_csv(
    caminho,
    sep=",",
    encoding="latin1",
    usecols=colunas,
    dtype={
        "ID_MN_RESI": "string",
        "NU_IDADE_N": "Int64"
    },
    chunksize=50_000
):

    # Organizar as colunas na ordem definida
    parte = parte[colunas]
    
    # Selecionar apenas residentes na Bahia
    bahia = parte[parte["SG_UF"] == 29]

    # Percorrer os registros selecionados
    for registro in bahia.itertuples(index=False, name=None):

        contador += 1

        # Preencher inicialmente o reservatório
        if len(amostra) < TAMANHO_AMOSTRA:
            amostra.append(registro)

        else:
            # Sortear uma posição para possível substituição
            sorteio = gerador.randrange(contador)

            if sorteio < TAMANHO_AMOSTRA:
                amostra[sorteio] = registro
                
# Conferir o resultado da amostragem
print("\nRESULTADO DA AMOSTRAGEM")
print("Total de registros elegíveis:", contador)
print("Tamanho da amostra:", len(amostra))

# Transformar a amostra em DataFrame
df_amostra = pd.DataFrame(amostra, columns=colunas)

# Conferir as primeiras linhas
print("\nPRIMEIROS REGISTROS DA AMOSTRA")
print(df_amostra.head())

# Caminho para salvar a amostra
arquivo_saida = (
    pasta_projeto
    / "dados"
    / "processados"
    / "amostra_dengue_bahia_2019.csv"
)

# Salvar a amostra
df_amostra.to_csv(
    arquivo_saida,
    index=False,
    encoding="utf-8-sig"
)

print("\nAMOSTRA SALVA COM SUCESSO!")
print("Arquivo:", arquivo_saida)