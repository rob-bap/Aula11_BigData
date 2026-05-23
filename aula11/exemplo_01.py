import pandas as pd

#   dicionario
dados = {
    "cargos": ["assisencia", "auxiliar", "gerente"],
    "salarios": [2500, 1800, 7500]
}

print("\nDICIONÁRIOS: Infrmações dos Funcionarios: ")
print(30 * "-")
print(dados)
print(dados["cargos"][-1])
print(dados["salarios"][0])

# Pandas
# ----------------------------------------------------
print("\DATAFRAME (PANDAS)")
print(30 * "-")

df_dados = pd.DataFrame(dados)
print(df_dados)
print(df_dados["cargos"])   # Séries
print(df_dados["salarios"].sum())   # Total
print(df_dados["salarios"].max())   # Maior
print(df_dados["salarios"].min())   # Menor
print(df_dados["salarios"].mean())   # Média