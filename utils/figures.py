import pandas as pd
import plotly.express as px

from utils.config import ORDERS, COLORS


def plot_hourly(data):
    """Average rentals for each hour, split by working day / weekend."""
    grouped = data.groupby(["hr", "day_type"], as_index=False)["cnt"].mean()
    fig = px.line(
        grouped, x="hr", y="cnt", color="day_type", markers=True,
        color_discrete_map=COLORS,
        category_orders={"day_type": ORDERS["day_type"]},
        labels={"hr": "Hour of day", "cnt": "Average rentals", "day_type": ""},
        title="Average rentals by hour of day",
    )
    fig.update_xaxes(dtick=2)
    return fig


def plot_users(data):
    """Casual vs registered users by hour."""
    grouped = data.groupby("hr", as_index=False)[["casual", "registered"]].mean()
    fig = px.area(
        grouped, x="hr", y=["casual", "registered"],
        labels={"hr": "Hour of day", "value": "Average rentals", "variable": ""},
        title="Casual vs registered users",
    )
    fig.update_xaxes(dtick=2)
    return fig


def plot_month(data):
    """Average rentals per month, one bar per year."""
    grouped = data.groupby(["month", "year"], as_index=False)["cnt"].mean()
    fig = px.bar(
        grouped, x="month", y="cnt", color="year", barmode="group",
        color_discrete_map=COLORS,
        category_orders={"month": ORDERS["month"]},
        labels={"month": "Month", "cnt": "Average rentals", "year": "Year"},
        title="Average rentals by month",
    )
    return fig


def plot_weather(data):
    """Average rentals for each weather type."""
    grouped = data.groupby("weather", as_index=False)["cnt"].mean()
    fig = px.bar(
        grouped, x="weather", y="cnt",
        category_orders={"weather": ORDERS["weather"]},
        labels={"weather": "Weather", "cnt": "Average rentals"},
        title="Average rentals by weather",
    )
    return fig


def plot_temperature(data):
    """Average rentals for each 5°C temperature group."""
    bins = list(range(-5, 50, 5))
    labels = [f"{b} to {b + 5}" for b in bins[:-1]]
    temp_group = pd.cut(data["temp_c"], bins=bins, labels=labels)
    grouped = (
        data.groupby(temp_group, observed=True)["cnt"].mean().reset_index()
    )
    grouped.columns = ["temp_range", "cnt"]
    fig = px.bar(
        grouped, x="temp_range", y="cnt",
        labels={"temp_range": "Temperature range (°C)", "cnt": "Average rentals"},
        title="Average rentals by temperature",
    )
    return fig


def plot_heatmap(data):
    """Average rentals by weekday and hour."""
    pivot = data.pivot_table(index="weekday", columns="hr", values="cnt", aggfunc="mean")
    pivot = pivot.reindex([d for d in ORDERS["weekday"] if d in pivot.index])
    fig = px.imshow(
        pivot, aspect="auto", color_continuous_scale="YlOrRd",
        labels={"x": "Hour of day", "y": "Weekday", "color": "Avg rentals"},
        title="Average rentals: weekday vs hour",
    )
    return fig
