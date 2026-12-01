# REDD+ Screener (work in progress)

Checking forest carbon (REDD+) claims against public satellite forest-loss data, using Peru as a case study.

REDD+ projects earn carbon credits for deforestation they say they prevented. That depends on a **baseline**: how much forest would have been lost without the project. If the baseline is too high, a project is credited for emissions that were never going to happen. This project builds a transparent way to test those baselines.

## What it does so far

| Script | What it does |
|---|---|
| `country_loss_rates.py` | Peru's annual forest loss rate, 2001-2025 |
| `region_comparison.py` | Madre de Dios vs the rest of Peru |
| `loss_drivers.py` | What drives loss: mining, agriculture, fire, logging |
| `counterfactual.py` | A calibrated counterfactual baseline for a pretend project in Tambopata |

`Counterfactual_Analysis.xlsx` is the same counterfactual built in Excel, used to cross-check the Python results. Both give the same answer to the hectare.

## Key findings

**1. The choice of reference area changes the baseline.**
Until about 2018, Madre de Dios lost forest more slowly than the rest of Peru. A project there using a national average as its baseline would have overstated the threat.

![Madre de Dios vs Peru](madre_de_dios_vs_peru.png)

**2. Different regions face different risks.**
In Madre de Dios, agriculture caused about 49% of primary forest loss since 2002 and gold mining about 33%, with mining up roughly 20x since 2002 (a leakage risk). In Ucayali, agriculture dominates (72.5%), there is almost no mining, and fire has risen every year since 2022 (a permanence risk).

![Drivers in Madre de Dios](drivers_madre_de_dios.png)
![Drivers in Ucayali](drivers_ucayali.png)

**3. A calibrated counterfactual finds no avoided deforestation where a flat baseline claims a lot.**
I treated Tambopata as a pretend project area from 2010 and used its neighbours (Manu and Tahuamanu) as the reference:
- Before 2010 (2005-2009), Tambopata lost forest **1.63x** as fast as its neighbours (the calibration factor).
- Applying that to the neighbours' actual loss from 2010-2025 (excluding 2024), Tambopata lost **5,239 ha more** than expected, so the data supports **no avoided deforestation**.
- A developer claiming a flat 1% a year baseline would claim about **343,500 ha** avoided, roughly **137 million credits** at an illustrative 400 tCO2/ha.

**4. Shocks in the reference area can create false credits.**
In 2024, a fire spike in Tahuamanu (25,000 ha, about four times normal) would have produced about 23,000 ha of artificial "avoided deforestation" in Tambopata. I excluded 2024 from the totals and documented why.

## Method
1. Loss rate = hectares lost / forest at the start of the year (rates, not hectares, so areas of different size are comparable).
2. Calibration factor = project area's average loss rate / reference area's, over the 5 years before the start.
3. Counterfactual rate = calibration factor x the reference area's actual loss rate each year.
4. Avoided loss = counterfactual loss - actual loss.

## Limitations
- Province totals, not real project boundaries. The next stage uses satellite pixels inside a real project and a ring around it.
- Tree cover loss misses degradation (e.g. selective logging) and does not measure carbon directly.
- The satellite method changed in 2011, so loss before and after 2011 is not perfectly comparable.
- Loss drivers are assigned per 1 km area over the whole period, not per pixel per year.
- 400 tCO2/ha is illustrative.

## Next steps
- Sensitivity testing (calibration window, reference area, shock years)
- A weighted scorecard: baseline, additionality, leakage, permanence
- Apply it to a real REDD+ project boundary using 30 m satellite data

## Run it
```
pip install -r requirements.txt
python counterfactual.py
```
The scripts expect `data/PER.xlsx` (Global Forest Watch country download for Peru).

## Data
Global Forest Watch, tree cover loss statistics for Peru, from Hansen/UMD/Google/USGS/NASA Global Forest Change (CC BY 4.0).

---
Anjela Jose, MSc Climate Change, Management & Finance, Imperial College London