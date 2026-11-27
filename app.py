import streamlit as st

from utils.data import load_data
from utils.config import ORDERS
from utils.figures import (
    plot_hourly, plot_users, plot_month,
    plot_weather, plot_temperature, plot_heatmap,
)

st.set_page_config(page_title="Bike Sharing Analysis", layout="wide")
df = load_data()

st.title("Bike Sharing Demand Analysis")
st.caption("Data from https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset")
st.write("**Question:** what drives the number of bike rentals, and when is demand highest?")

st.sidebar.header("Filters")

show_data = st.sidebar.checkbox("Show sample data")
if show_data:
    st.dataframe(df.head(100), hide_index=True)

years = st.sidebar.multiselect("Year", sorted(df["year"].unique()), default=sorted(df["year"].unique()))
seasons = st.sidebar.multiselect("Season", ORDERS["season"], default=ORDERS["season"])
weathers = st.sidebar.multiselect("Weather", ORDERS["weather"], default=ORDERS["weather"])
day_type = st.sidebar.radio("Day type", ["All"] + ORDERS["day_type"], horizontal=True)

st.sidebar.markdown("**Made by [Mohamed Khaled](https://www.linkedin.com/in/mohamedd11/)**")

data = df[
    df["year"].isin(years)
    & df["season"].isin(seasons)
    & df["weather"].isin(weathers)
]
if day_type != "All":
    data = data[data["day_type"] == day_type]

if data.empty:
    st.warning("No data for these filters. Please change them.")
    st.stop()

busiest_hour = data.groupby("hr")["cnt"].mean().idxmax()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total rentals", f"{data['cnt'].sum():,}", border=True)
col2.metric("Average per hour", f"{data['cnt'].mean():.0f}", border=True)
col3.metric("Busiest hour", f"{busiest_hour}:00", border=True)
col4.metric("Registered users", f"{data['registered'].sum() / data['cnt'].sum():.0%}", border=True)


tab1, tab2, tab3 = st.tabs(["When do people ride?", "Weather & season", "Heatmap"])

with tab1:
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(plot_hourly(data), width="stretch")
    with c2:
        st.plotly_chart(plot_users(data), width="stretch")

with tab2:
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(plot_month(data), width="stretch")
    with c2:
        st.plotly_chart(plot_weather(data), width="stretch")
    st.plotly_chart(plot_temperature(data), width="stretch")

with tab3:
    st.plotly_chart(plot_heatmap(data), width="stretch")


st.divider()
st.header("Conclusion")
st.markdown(
    """
- **Commuting drives demand.** On working days there are two peaks, at about 8 AM and 5-6 PM.
  On weekends and holidays there is one smooth peak around midday.
- **Most riders are registered users (about 81%)**, which also points to commuters.
- **Weather matters.** Clear days have the most rentals (about 205 per hour) and heavy rain or snow the fewest (about 74).
- **Warmer is better.** Rentals rise steadily with temperature, from about 50 per hour below 5°C
  to over 300 per hour above 30°C.
- **Season matters.** Rentals peak from May to October and are lowest in winter.
- **The system is growing.** 2012 had about 63% more rentals per hour than 2011.
- **Recommendation:** put more bikes at stations before the rush hours on working days,
  and schedule maintenance in winter or bad weather, when demand is lowest.
"""
)
