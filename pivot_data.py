import pandas as pd

df = pd.read_excel("faostat.xlsx")

pivot = df.pivot_table(
    index=["Area","Item","Year"],
    columns="Element",
    values="Value"
).reset_index()

pivot.columns.name = None
pivot.to_csv("cleaned.csv", index=False)

print("cleaned.csv created")