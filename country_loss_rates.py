import pandas as pd

df = pd.read_excel("data/PER.xlsx", sheet_name="Country tree cover loss")
row = df[df["threshold"] == 30].iloc[0]
forest = row["extent_2000_ha"]
for year in range(2001, 2026):
    l = row[f"tc_loss_ha_{year}"]
    rate = (l / forest) * 100
    print(f"{year}: forest at start {forest} ha, lost {l} ha, loss rate {rate:.3f}%")
    forest = forest - l