import streamlit as st
import pandas as pd
import plotly.express as px

# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Smart Rental Housing Analytics",
    layout="wide"
)

# =====================================
# LOAD DATASET
# =====================================

data = pd.read_csv("data/rental_data.csv")

print((data["BHK"].value_counts(normalize=True) * 100).round(2))

# =====================================
# DASHBOARD TITLE
# =====================================

st.title("🏠 Smart Rental Housing Analytics Dashboard")



# =====================================
# SIDEBAR FILTERS
# =====================================

st.sidebar.header("🔍 Filter Rental Properties")

# City Filter
selected_city = st.sidebar.selectbox(
    "Select City",
    ["All"] + list(data["City"].unique())
)

# BHK Filter
bhk = st.sidebar.selectbox(
    "Select BHK",
    ["All"] + list(data["BHK"].unique())
)

# Furnishing Filter
furnishing = st.sidebar.selectbox(
    "Select Furnishing",
    ["All"] + list(data["Furnishing"].unique())
)

# Occupancy Type Filter
occupancy = st.sidebar.selectbox(
    "Select Occupancy Type",
    ["All"] + list(data["OccupancyType"].unique())
)


# Parking Filter
parking = st.sidebar.selectbox(
    "Parking Available",
    ["All"] + list(data["Parking"].unique())
)

# Gated Society Filter
gated = st.sidebar.selectbox(
    "Gated Society",
    ["All"] + list(data["GatedSociety"].unique())
)

# =====================================
# FILTER LOGIC
# =====================================

filtered_data = data.copy()

if selected_city != "All":
    filtered_data = filtered_data[
        filtered_data["City"] == selected_city
    ]

if bhk != "All":
    filtered_data = filtered_data[
        filtered_data["BHK"] == bhk
    ]

if furnishing != "All":
    filtered_data = filtered_data[
        filtered_data["Furnishing"] == furnishing
    ]

if occupancy != "All":
    filtered_data = filtered_data[
        filtered_data["OccupancyType"] == occupancy
    ]


if parking != "All":
    filtered_data = filtered_data[
        filtered_data["Parking"] == parking
    ]

if gated != "All":
    filtered_data = filtered_data[
        filtered_data["GatedSociety"] == gated
    ]


# =====================================
# DASHBOARD METRICS
# =====================================

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Properties",
    len(filtered_data)
)

col2.metric(
    "Average Rent",
    f"₹{int(filtered_data['Rent'].mean()) if not filtered_data.empty else 0}"
)

col3.metric(
    "Total Locations",
    filtered_data["Location"].nunique()
)

col4.metric(
    "Average Deposit",
    f"₹{int(filtered_data['Deposit'].mean()) if not filtered_data.empty else 0}"
)


# =====================================
# SHOW FILTERED DATA
# =====================================

st.subheader("📋 Filtered Rental Properties")

st.dataframe(filtered_data)

# =====================================
# RENT ANALYSIS
# =====================================

st.subheader("📊 Average Rent by Location")

rent_data = filtered_data.groupby("Location")["Rent"].mean().reset_index()

fig1 = px.bar(
    rent_data,
    x="Location",
    y="Rent",
    text="Rent",
    color="Rent",
    color_discrete_sequence=["#2563eb"],
    title="Average Rent by Location"
)

st.plotly_chart(fig1, width="stretch")

# =====================================
# BHK DISTRIBUTION
# =====================================

st.subheader("🏢 BHK Distribution")

bhk_data = filtered_data["BHK"].value_counts().reset_index()

bhk_data.columns = ["BHK", "Count"]

fig2 = px.pie(
    bhk_data,
    names="BHK",
    values="Count",
    title="BHK Distribution",
    color_discrete_sequence=["#7c3aed", "#8b5cf6", "#a78bfa", "#c4b5fd"]
)

st.plotly_chart(fig2, width="stretch")

# =====================================
# FURNISHING ANALYSIS
# =====================================

st.subheader("🛋 Furnishing Status Analysis")

furnishing_data = filtered_data["Furnishing"].value_counts().reset_index()

furnishing_data.columns = ["Furnishing", "Count"]

fig3 = px.pie(
    furnishing_data,
    names="Furnishing",
    values="Count",
    title="Furnishing Status Distribution",
    color_discrete_sequence=["#7c3aed", "#8b5cf6", "#a78bfa", "#c4b5fd"]
)

st.plotly_chart(fig3, width="stretch")

# =====================================
# OCCUPANCY TYPE ANALYSIS
# =====================================

st.subheader("🏠 Occupancy Type Analysis")

occupancy_data = filtered_data["OccupancyType"].value_counts().reset_index()

occupancy_data.columns = ["Occupancy Type", "Count"]

fig4 = px.bar(
    occupancy_data,
    x="Occupancy Type",
    y="Count",
    text="Count",
    color="Count",
    color_discrete_sequence=["#2563eb"],
    title="Occupancy Type Distribution"
)

st.plotly_chart(fig4, width="stretch")


# =====================================
# DEPOSIT ANALYSIS
# =====================================

st.subheader("💰 Average Deposit by Location")

deposit_data = filtered_data.groupby("Location")["Deposit"].mean().reset_index()

fig6 = px.bar(
    deposit_data,
    x="Location",
    y="Deposit",
    text="Deposit",
    color="Deposit",
    color_discrete_sequence=["#2563eb"],
    title="Average Deposit by Location"
)

st.plotly_chart(fig6, width="stretch")

# =====================================
# TOP EXPENSIVE Location
# =====================================

st.subheader("🏙 Top Expensive Location")

area_data = filtered_data.groupby("Location")["Rent"].mean().reset_index()

area_data = area_data.sort_values(
    by="Rent",
    ascending=False
).head(10)

fig7 = px.bar(
    area_data,
    x="Location",
    y="Rent",
    text="Rent",
    color="Rent",
    color_discrete_sequence=["#2563eb"],
    title="Top Expensive Rental Location"
)

st.plotly_chart(fig7, width="stretch")

# =====================================
# DESCRIPTIVE STATISTICS
# =====================================

st.subheader("📊 Descriptive Statistics")

st.dataframe(filtered_data.describe())

# =====================================
# RECOMMENDATION SYSTEM
# =====================================

st.subheader("🏠 Recommended Flats")

budget = st.number_input(
    "Enter Your Budget",
    min_value=5000,
    max_value=100000,
    step=1000
)

recommended_flats = filtered_data[
    filtered_data["Rent"] <= budget
]

recommended_flats = recommended_flats.sort_values(
    by="Rent"
)

if not recommended_flats.empty:

    st.success("✅ Matching Flats Found")

    st.subheader("🏠 Rental Recommendations")

    st.dataframe(recommended_flats)

else:

    st.warning("❌ No Matching Flats Found")