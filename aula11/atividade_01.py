import pandas as pd

filmes = {
    "Nome": ["2 Coelhos", "Ainda Estou Aqui", "A Prórpria Carne"],
    "Ano": [2012, 2024, 2025],
    "Gênero": ["Suspense/Ação", "Drama", "Terror"]
}

df_filmes = pd.DataFrame(filmes)

print(df_filmes)
print()
print(df_filmes["Nome"])
print()
print(df_filmes["Ano"].max())
print()
print(df_filmes["Ano"].min())
print()
print(df_filmes["Ano"].mean())