import streamlit as st
import pandas as pd
import altair as alt

# ============================================================
# GROUP MEMBERS
# ============================================================
st.title("Washington State Electric Vehicle Population Dashboard")
st.markdown("**Group 07:** Ashwin Shanmugam, Harshvardhan Sekar, Ramprasath Loganda Sureshbabu")

# ============================================================
# LARGE DATA PLAN
# ============================================================
st.markdown("""
> **Note on dataset size:** This dataset is approximately 65 MB (~280,000 rows), which exceeds
> GitHub's file upload limit of 25 MB. To handle this, we load the data directly from the
> Washington State Department of Licensing's public API URL at runtime, so the CSV never
> needs to be stored in the repository.

**Data Source:** [Washington State Department of Licensing — Electric Vehicle Population Data](https://data.wa.gov/Transportation/Electric-Vehicle-Population-Data/f6w7-q2d2)
(loaded live via the public API at runtime)
""")

# ============================================================
# LOAD DATA VIA URL
# ============================================================
DATA_URL = "https://data.wa.gov/api/views/f6w7-q2d2/rows.csv?accessType=DOWNLOAD"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_URL)
    # Clean up column names for easier use
    df.columns = df.columns.str.strip()
    # Parse Model Year as int (drop rows where it's missing)
    df = df.dropna(subset=["Model Year"])
    df["Model Year"] = df["Model Year"].astype(int)
    # Keep only reasonable model years (filter out data-entry errors)
    df = df[(df["Model Year"] >= 2010) & (df["Model Year"] <= 2025)]
    return df

df = load_data()

# ============================================================
# DASHBOARD DESCRIPTION WRITE-UP
# ============================================================
st.markdown("---")
st.subheader("About This Dashboard")
st.markdown("""
Washington State has seen explosive growth in electric vehicle (EV) adoption over the
past decade, and this dashboard lets you explore that trend interactively using
registration data from the Washington State Department of Licensing. The dataset
contains over 260,000 vehicle records spanning model years 2010 through 2025.
Registrations began with just a few hundred vehicles in 2010–2011, grew to
around 3,000–5,000 per year by 2013–2016, then accelerated rapidly — jumping
66% in 2017 and reaching over 60,000 in 2023 alone.

The top chart (the **"driver" plot**) shows total EV registrations per model year,
color-coded by vehicle type — **BEV** (Battery Electric Vehicle, meaning fully electric)
and **PHEV** (Plug-in Hybrid Electric Vehicle, which has both a battery and a gas engine).
**Click on any bar** to select a model year, and the bottom chart (the **"driven" plot**)
will update to show the top 10 manufacturers for that year. For example, click 2018
and you'll see Tesla surge to the top as the Model 3 hit the market. Click 2024 and
Tesla still leads by a wide margin, but you'll notice newer entrants like Rivian and
Jeep appearing in the top 10 — brands that weren't in the data just a few years earlier.
The sidebar provides additional filters for county and vehicle type to explore further.
""")

# ============================================================
# SIDEBAR FILTERS
# ============================================================
st.sidebar.header("Filters")

# County filter
all_counties = sorted(df["County"].dropna().unique())
selected_counties = st.sidebar.multiselect(
    "Select County (leave empty for all):",
    options=all_counties,
    default=[]
)

# EV type filter
ev_types = df["Electric Vehicle Type"].dropna().unique().tolist()
selected_ev_types = st.sidebar.multiselect(
    "Select EV Type (leave empty for all):",
    options=ev_types,
    default=[]
)

# Apply sidebar filters
filtered_df = df.copy()
if selected_counties:
    filtered_df = filtered_df[filtered_df["County"].isin(selected_counties)]
if selected_ev_types:
    filtered_df = filtered_df[filtered_df["Electric Vehicle Type"].isin(selected_ev_types)]

st.sidebar.markdown("---")
st.sidebar.metric("Total Vehicles (filtered)", f"{len(filtered_df):,}")

# ============================================================
# DRIVER PLOT — Registrations by Model Year
# ============================================================
st.markdown("---")
st.subheader("Driver Plot: EV Registrations by Model Year")

# Aggregate data for driver plot
driver_data = (
    filtered_df
    .groupby(["Model Year", "Electric Vehicle Type"])
    .size()
    .reset_index(name="Count")
)

# Short labels for EV type
driver_data["EV Type"] = driver_data["Electric Vehicle Type"].map({
    "Battery Electric Vehicle (BEV)": "BEV",
    "Plug-in Hybrid Electric Vehicle (PHEV)": "PHEV"
})

# Create an Altair selection for clicking on a bar
year_selection = alt.selection_point(fields=["Model Year"], empty="all")

driver_chart = (
    alt.Chart(driver_data)
    .mark_bar()
    .encode(
        x=alt.X("Model Year:O", title="Model Year"),
        y=alt.Y("Count:Q", title="Number of Registrations"),
        color=alt.Color(
            "EV Type:N",
            scale=alt.Scale(
                domain=["BEV", "PHEV"],
                range=["#2a9d8f", "#e76f51"]
            ),
            title="Vehicle Type"
        ),
        opacity=alt.condition(year_selection, alt.value(1.0), alt.value(0.3)),
        tooltip=["Model Year:O", "EV Type:N", "Count:Q"]
    )
    .properties(width=700, height=350)
    .add_params(year_selection)
)

# Render the driver chart and capture the selection
driver_event = st.altair_chart(driver_chart, use_container_width=True, on_select="rerun")

# ============================================================
# DETERMINE SELECTED YEAR FROM CLICK
# ============================================================
selected_year = None

# Extract the selected year from the event
if driver_event and "selection" in driver_event:
    points = driver_event["selection"].get("param_1", [])
    if points and len(points) > 0:
        # points is a list of dicts like [{"Model Year": 2022}]
        selected_year = points[0].get("Model Year", None)

if selected_year:
    st.info(f"Selected Model Year: **{selected_year}** — the driven plot below is filtered to this year. Click an empty area to reset.")
    driven_subset = filtered_df[filtered_df["Model Year"] == selected_year]
else:
    st.info("Click any bar above to filter the driven plot below by model year. Currently showing all years.")
    driven_subset = filtered_df

# ============================================================
# DRIVEN PLOT — Top 10 Makes for Selected Year
# ============================================================
st.subheader("Driven Plot: Top 10 Vehicle Makes" + (f" in {selected_year}" if selected_year else " (All Years)"))

driven_data = (
    driven_subset
    .groupby("Make")
    .size()
    .reset_index(name="Count")
    .nlargest(10, "Count")
)

driven_chart = (
    alt.Chart(driven_data)
    .mark_bar()
    .encode(
        x=alt.X("Count:Q", title="Number of Registrations"),
        y=alt.Y("Make:N", sort="-x", title="Vehicle Make"),
        color=alt.Color(
            "Make:N",
            scale=alt.Scale(scheme="tableau10"),
            legend=None
        ),
        tooltip=["Make:N", "Count:Q"]
    )
    .properties(width=700, height=350)
)

st.altair_chart(driven_chart, use_container_width=True)

# ============================================================
# CONTEXTUAL DATASETS
# ============================================================
st.markdown("---")
st.subheader("Contextual Datasets")

st.markdown("""
1. **Alternative Fuels Station Locator (AFDC / NREL)**
   - **URL:** [https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/](https://developer.nrel.gov/docs/transportation/alt-fuel-stations-v1/)
   - **Why it's useful:** This dataset contains the locations of every public EV charging
     station in the United States, including Washington State. By pairing county-level EV
     registration counts from our dataset with charger counts per county, we can investigate
     whether charging infrastructure is keeping pace with adoption — for example, King County
     holds nearly half of all EVs in the state, but does it also hold a proportional share of
     chargers? This infrastructure-gap analysis would add a critical policy dimension to our
     final story.

2. **Washington State EV Tax Incentive Timeline**
   - **URL:** [https://afdc.energy.gov/laws/state?state=WA](https://afdc.energy.gov/laws/state?state=WA)
   - **Why it's useful:** This dataset catalogs state and federal EV incentive policies
     (tax credits, sales-tax exemptions) by effective date. Overlaying policy start dates
     on our year-over-year adoption curve could reveal whether specific incentives caused
     spikes in registrations — for instance, the 101% year-over-year jump in 2023
     may correlate with expanded federal tax credits under the Inflation Reduction Act.
""")