import pandas as pd

df = pd.read_csv("sales.csv")

print("ROLL-UP")
print(df.groupby("Category")["Sales"].sum())

print("\nDRILL-DOWN")
print(df.groupby(["Category","Product"])["Sales"].sum())

print("\nSLICE")
print(df[df["Year"] == 2024])

print("\nDICE")
print(df[(df["Category"]=="Electronics") &
         (df["Region"]=="North")])

print("\nPIVOT")
print(pd.pivot_table(df,
                     values="Sales",
                     index="Region",
                     columns="Category",
                     aggfunc="sum"))