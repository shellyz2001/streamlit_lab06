import pandas as pd
import streamlit as st


@st.cache_data(show_spinner=False)
def load_data(path: str) -> pd.DataFrame:
    """Loading a small CSV and caching it so the app stays responsive."""
    df = pd.read_csv(path)

    # TODO (OPTIONAL): Parse created_date as datetime for time-based filters
    # HINT: pd.to_datetime
    df["created_date"] = pd.to_datetime(df["created_date"], errors="coerce")
    return df

