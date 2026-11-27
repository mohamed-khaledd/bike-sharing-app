import pandas as pd
import streamlit as st

from utils.config import SEASONS, WEATHER, DAY_TYPES, WEEKDAYS, MONTHS


@st.cache_data
def load_data():
    """Read hour.csv and add readable columns."""
    df = pd.read_csv("data/hour.csv", parse_dates=["dteday"])

    df["season"] = df["season"].map(SEASONS)
    df["weather"] = df["weathersit"].map(WEATHER)
    df["day_type"] = df["workingday"].map(DAY_TYPES)
    df["weekday"] = df["weekday"].map(WEEKDAYS)
    df["year"] = (df["yr"] + 2011).astype(str)
    df["month"] = df["mnth"].map(MONTHS)
    df["temp_c"] = df["temp"] * 41
    return df
