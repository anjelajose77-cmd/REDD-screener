import pandas as pd

regions = pd.read_excel("data/PER.xlsx", sheet_name="Subnational 1 tree cover loss")
mdd = regions[(regions["subnational1"] == "Madre de Dios") & (regions["threshold"] == 30)].iloc[0]
def loss_rates(forest, losses):
    rates = []
    for l in losses:
        rate = (l / forest) * 100
        rates.append(rate)
        forest = forest - l
    return rates
years = list(range(2001, 2026))
mdd_losses = [mdd[f"tc_loss_ha_{y}"] for y in years]
mdd_rates = loss_rates(mdd["extent_2000_ha"], mdd_losses)

country = pd.read_excel("data/PER.xlsx", sheet_name="Country tree cover loss")
peru = country[country["threshold"] == 30].iloc[0]

rest_forest = peru["extent_2000_ha"] - mdd["extent_2000_ha"]
rest_losses = [peru[f"tc_loss_ha_{y}"] - mdd[f"tc_loss_ha_{y}"] for y in years]
rest_rates = loss_rates(rest_forest, rest_losses)
print(rest_rates[0])

import matplotlib.pyplot as plt

plt.figure(figsize=(9, 4))
plt.plot(years, mdd_rates, label="Madre de Dios", color="darkgreen", linewidth=2)
plt.plot(years, rest_rates, label="Rest of Peru", color="grey", linewidth=2)
plt.title("Annual forest loss rate: Madre de Dios vs rest of Peru")
plt.ylabel("% of remaining forest lost per year")
plt.legend()
plt.tight_layout()
plt.savefig("madre_de_dios_vs_peru.png", dpi=150)
plt.show()