"""
Projeto: Análise epidemiológica da dengue na Bahia
Arquivo: 01_inspecionar_dados.py

Descrição:
    Realiza a contagem dos registros de notificações de dengue
    referentes a residentes no estado da Bahia, a partir da base
    de dados do SINAN de 2019.

    A leitura do arquivo é realizada em blocos (chunks), utilizando
    exclusivamente a coluna SG_UF, com o objetivo de reduzir o
    consumo de memória durante o processamento.

Entrada:
    dados/brutos/DENGBR19.csv

Procedimentos:
    1. Leitura da coluna SG_UF em blocos de 100.000 registros.
    2. Identificação dos registros com código de UF igual a 29.
    3. Contagem acumulada dos registros de residentes na Bahia.
    4. Exibição do total encontrado.

Critério de seleção:
    - Variável: SG_UF.
    - Código: 29 (Bahia).
    - Unidade de contagem: registro de notificação.

Saída:
    Exibição, no terminal, do total de registros de residentes
    na Bahia identificados na base de 2019.

Versionamento e armazenamento:
    - A base de dados bruta permanece armazenada localmente.
    - O diretório dados/brutos/ é ignorado pelo Git, conforme
      configuração do arquivo .gitignore.
    - Os arquivos de dados não são enviados ao GitHub.
    - Os scripts e a documentação são versionados no repositório.

Dependências:
    - pandas

Execução:
    python scripts/01_inspecionar_dados.py
"""

# Script de inspeção, utilizando pandas (importar, organizar e analisar a tabela de dados)

import pandas as pd
from pathlib import Path

# Identificar a pasta principal do projeto
pasta_projeto = Path(__file__).resolve().parent.parent

# Caminho do arquivo original
caminho = pasta_projeto / "dados" / "brutos" / "DENGBR19.csv"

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
