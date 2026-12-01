import pandas as pd
import matplotlib.pyplot as plt
drivers=pd.read_excel("data/PER.xlsx", sheet_name="Subnational 1 primary drivers")
def driver_table(region): 
    rows=drivers[(drivers["subnational1"] == region) & (drivers["threshold"] == 30)]
    return rows.pivot(index="year", columns="driver", values="tc_loss_ha").fillna(0)
def plot_drivers(region):
    table = driver_table(region)
    table.plot(kind="bar", stacked=True, figsize=(11, 5), width=0.85)
    plt.title(f"Primary forest loss by driver: {region}")
    plt.ylabel("hectares lost")
    plt.xlabel("")
    plt.legend(fontsize=8, frameon=False)
    plt.tight_layout()
    plt.savefig(f"drivers_{region.replace(' ', '_').lower()}.png", dpi=150)
    plt.close()
for region in ["Madre de Dios", "Ucayali"]:
    table = driver_table(region)
    print(f"\n=== {region} ===")
    print(table.loc[2020:2025])
    shares = table.sum() / table.sum().sum() * 100
    print("\nShare of all primary forest loss, 2002-2025 (%):")
    print(shares.sort_values(ascending=False).round(1))
    plot_drivers(region)
    