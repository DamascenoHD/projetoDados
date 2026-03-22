import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("dados.xlsx", header=3)
df.columns = df.iloc[0]
df = df[1:]
df.columns = df.columns.str.strip()
df = df.iloc[1]

df.columns = ["População"]
df = df.reset_index()
df.columns = ["Trimestre", "População"]
df = df[1:]
df["População"] = pd.to_numeric(df["População"], errors="coerce")
print(df)

plt.figure()
plt.plot(df["Trimestre"], df["População"])

plt.title("População brasileira acima de 14 anos")
plt.xlabel("Trimestre")
plt.ylabel("Número de pessoas (milhares)")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

plt.savefig("grafico_pop_acima_14.png")
