# ⚡ Charged Up: How Competition Transformed Washington's EV Market

Interactive data visualization project exploring how Washington State went from a two-brand electric vehicle niche to a 41-brand competitive market, and what that shift means for Tesla, for buyers and for charging infrastructure.

Built for **IS 445 – Data Visualization** at the **University of Illinois Urbana-Champaign** (Spring 2026) by Group 07.

| | Live app | Code |
|---|---|---|
| **Phase 3 – Data article** (final) | [Open on Hugging Face Spaces](https://huggingface.co/spaces/UIUC-IS445-Group07/IS445-Final-Project-Phase-3-EV-Article) | [`phase3-article/`](phase3-article/) |
| **Phase 2 – Interactive dashboard** | [Open on Hugging Face Spaces](https://huggingface.co/spaces/UIUC-IS445-Group07/IS445-Final-Project-Phase-2-EV-Dashboard) | [`phase2-dashboard/`](phase2-dashboard/) |

> The live apps are hosted by the team's Hugging Face organization, [UIUC-IS445-Group07](https://huggingface.co/UIUC-IS445-Group07). This repository is a mirror of the source code for portfolio purposes.

---

## Key findings

- **The boom:** Washington EV registrations grew from a handful in 2010 to **60,000+ new EVs in 2023 alone**, and fully electric BEVs are steadily gaining on plug-in hybrids.
- **Tesla's shrinking slice:** The Model 3 pushed Tesla to about **55% of WA registrations by 2018**, peaking at **57% in 2020**, but its share fell to about **32% by 2024**.
- **Competition is the reason:** The market went from **2 brands in 2010 to 41 brands in 2024**. Hyundai (IONIQ 5), Rivian (R1S/R1T, 8,000+ registrations since 2022) and legacy brands like Jeep all took share.
- **Different bets:** Tesla, Nissan, Rivian and Volkswagen sell only BEVs in Washington, while Toyota's electrified sales are just **16% BEV** (mostly PHEVs like the RAV4 Prime) and BMW is split close to evenly.
- **Charging gap:** Registrations accelerated sharply after 2020 while public charging stations grew more steadily, so the number of EVs per public charger keeps rising.
- **Policy matters:** Adoption climbed after Washington's 2014 EV sales-tax exemption, sped up after its 2017 extension, and jumped most in 2021–2023 alongside the federal Inflation Reduction Act and the state's expanded exemption.

---

## What's inside

### Phase 3 – Data article (`phase3-article/`)
A scrollytelling article in Streamlit with linked, interactive Altair charts:

1. **The EV Boom** – registrations by model year, split BEV vs. PHEV (click a year to drill in)
2. **Tesla's Shrinking Slice of the Pie** – Tesla market share over time
3. **The Competition Wave** – number of EV brands entering the market
4. **Different Bets** – BEV vs. PHEV mix for the top manufacturers
5. **Model Explorer** – top models for any manufacturer you pick
6. **Charging Infrastructure vs. EV Adoption** – live data from the NREL Alternative Fuel Stations API
7. **Policy Milestones and EV Adoption** – registrations with state and federal incentive milestones overlaid
8. **Data Sources & Citations**

### Phase 2 – Interactive dashboard (`phase2-dashboard/`)
An exploratory dashboard built on a **driver → driven** interaction pattern: selecting a model year in the registrations chart filters a Top 10 Vehicle Makes chart, plus notes on contextual datasets for the final article.

---

## Data sources

| Dataset | Use |
|---|---|
| [Washington State DOL – Electric Vehicle Population Data](https://data.wa.gov/Transportation/Electric-Vehicle-Population-Data/f6w7-q2d2) | Primary dataset: every BEV/PHEV registered in WA (make, model, model year, type) |
| [NREL Alternative Fuel Stations API](https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/) | Public EV charging stations in WA over time |
| [U.S. DOE Alternative Fuels Data Center](https://afdc.energy.gov/) | State and federal EV policy and incentive milestones |

Data is loaded live at runtime, so no data files are stored in this repo.

---

## Tech stack

**Python** · **Streamlit** · **pandas** · **Altair** (Vega-Lite) · **Hugging Face Spaces** (hosting)

Visualization techniques used: linked selections, click-to-filter drill-downs, layered charts with annotation rules, dual-series comparisons and dropdown-driven views.

---

## Run locally

```bash
git clone https://github.com/Ramprasathls/washington-ev-market-viz.git
cd washington-ev-market-viz

# Final article
cd phase3-article
pip install -r requirements.txt
streamlit run app.py

# or the Phase 2 dashboard
cd ../phase2-dashboard
pip install -r requirements.txt
streamlit run app.py
```

The charging-station section uses NREL's public `DEMO_KEY`, which is rate-limited. For heavier use, get a free key at [developer.nrel.gov](https://developer.nrel.gov/signup/) and replace `NREL_API_KEY` in `phase3-article/app.py`.

---

## Team

Group 07, IS 445 Data Visualization, UIUC. All three members contributed equally to research, data analysis, visualization design and writing.

- **Ashwin Shanmugam**
- **Harshvardhan Sekar** – also maintains the team's Hugging Face deployment
- **Ramprasath Loganda Sureshbabu** – [GitHub](https://github.com/Ramprasathls)
