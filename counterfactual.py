
import pandas as pd

PROJECT = ["Tambopata"]
REFERENCE = ["Manu", "Tahuamanu"]
START = 2010
CALIBRATION = (2005, 2009)
EXCLUDE = [2024]
DEV_CLAIM = 0.01
TCO2_PER_HA = 400
YEARS = list(range(2001, 2026))

raw = pd.read_excel("data/PER.xlsx", sheet_name="Subnational 2 tree cover loss")
mdd = raw[(raw["subnational1"] == "Madre de Dios") & (raw["threshold"] == 30)]
mdd = mdd.set_index("subnational2")

def forest_at_start(forest, losses):
    """Forest at the start of each year: last year's forest minus last year's loss."""
    out = []
    for l in losses:
        out.append(forest)
        forest = forest - l
    return out

def area_numbers(names):
    """Forest in 2000 and loss per year, added up across the named provinces."""
    rows = mdd.loc[names]
    forest = rows["extent_2000_ha"].sum()
    losses = [rows[f"tc_loss_ha_{y}"].sum() for y in YEARS]
    return forest, losses

p_forest, p_loss = area_numbers(PROJECT)
r_forest, r_loss = area_numbers(REFERENCE)

t = pd.DataFrame(index=YEARS)
t["proj_loss"] = p_loss
t["proj_forest"] = forest_at_start(p_forest, p_loss)
t["proj_rate"] = t["proj_loss"] / t["proj_forest"]
t["ref_loss"] = r_loss
t["ref_forest"] = forest_at_start(r_forest, r_loss)
t["ref_rate"] = t["ref_loss"] / t["ref_forest"]

a, b = CALIBRATION
k = t.loc[a:b, "proj_rate"].mean() / t.loc[a:b, "ref_rate"].mean()

post = t.loc[START:].copy()
post["cf_rate"] = post["ref_rate"] * k
post["expected"] = post["cf_rate"] * post["proj_forest"]
post["avoided"] = post["expected"] - post["proj_loss"]
post["dev_expected"] = post["proj_forest"] * DEV_CLAIM
post["dev_avoided"] = post["dev_expected"] - post["proj_loss"]
post["include"] = ~post.index.isin(EXCLUDE)

kept = post[post["include"]]
avoided = kept["avoided"].sum()
dev_avoided = kept["dev_avoided"].sum()
credits = max(0, avoided) * TCO2_PER_HA
dev_credits = max(0, dev_avoided) * TCO2_PER_HA

print(f"Calibration factor: {k:.2f}")
print(post[["proj_loss", "cf_rate", "expected", "avoided", "dev_avoided"]].round(4))
print(f"\nYears excluded: {EXCLUDE}")
print(f"Avoided loss (analyst):   {avoided:,.0f} ha  -> {credits:,.0f} credits")
print(f"Avoided loss (developer): {dev_avoided:,.0f} ha  -> {dev_credits:,.0f} credits")