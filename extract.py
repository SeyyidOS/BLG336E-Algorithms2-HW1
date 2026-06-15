import pandas as pd

df = pd.read_excel("input.xlsx", sheet_name="INPUTS")
df[["alt_ft", "mach"]].to_csv("output.csv", index=False)
