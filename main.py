import pandas as pd
import matplotlib.pyplot as plt

# 1. Ler o arquivo
df = pd.read_excel("dados.xlsx", header=3) 

# 2. Ajustar colunas
print("ANTES:")
print(df.head())
df.columns = df.iloc[0]
print("DEPOIS DE AJUSTAR COLUNAS MAS ANTES DE REMOVER A SEGUNDA LINHA")
print(df.head())
df = df[1:]
print("DEPOIS DE REMOVER A SEGUNDA LINHA MAS ANTES DE REMOVER ESPAÇOS EXTRAS NAS COLUNAS")
print(df.head())
df.columns = df.columns.str.strip()
print("DEPOIS DE REMOVER ESPAÇOS EXTRAS")
print(df.head())

# 3. Renomear primeira coluna
df.rename(columns={df.columns[0]: "Indicador"}, inplace=True)
print("RENOMEADO")
print(df.head())
# 4. Filtrar desemprego
print("FILTRADO")
df_desemprego = df[df["Indicador"].str.contains("desocup", case=False, na=False)]
print(df_desemprego.head())

# 5. Transformar para formato de gráfico
df_plot = df_desemprego.drop(columns=["Indicador"]).T
print(df_plot)
df_plot.columns = ["Desemprego"]
print("AQUI MUDA O NOME DAS COLUNAS")
df_plot = df_plot.reset_index()
print(df_plot)
df_plot.columns = ["Trimestre", "Desemprego"]
print(df_plot)
# 6. Converter valores para número (importante)
df_plot["Desemprego"] = pd.to_numeric(df_plot["Desemprego"], errors="coerce")


# 7. Criar gráfico
plt.figure()
plt.plot(df_plot["Trimestre"], df_plot["Desemprego"])

plt.title("Desemprego no Brasil ao longo do tempo")
plt.xlabel("Trimestre")
plt.ylabel("Número de pessoas (milhares)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

plt.savefig("grafico_desemprego.png")