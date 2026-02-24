import pandas as pd
import plotly.express as px
import streamlit as st

from src.charts import plot_response_hist, plot_borough_bar


def header_metrics(df: pd.DataFrame) -> None:
    """Rendering header metrics. Placeholder values are intentional."""
    c1, c2, c3 = st.columns(3)

    # TODO (IN-CLASS): Replace these placeholders with real metrics from df
    # Suggestions:
    # - Total complaints (len(df))
    # - Median response time
    # - % from Web vs Phone vs App (pick one)
    total = len(df)
    median_rt = round(df["response_time_days"].median(), 1) if not df.empty else "—"
    most_common = (
        df["complaint_type"].value_counts().idxmax() if not df.empty else "—"
    )

    with c1:
        st.metric("Total complaints", "TODO")
    with c2:
        st.metric("Median response (days)", "TODO")
    with c3:
        st.metric("Most common complaint", "TODO")


def body_layout_tabs(df: pd.DataFrame) -> None:
    """Tabs layout with 3 default tabs."""
    t1, t2, t3 = st.tabs(["Distribution", "By Borough", "Table"])

    with t1:
        st.subheader("Response Time Distribution")
        plot_response_hist(df)

        # TODO (IN-CLASS): Add a short interpretation sentence under the chart
        if not df.empty:
            median_rt = round(df["response_time_days"].median(), 1)
            st.caption(
                f"The distribution is right-skewed, with most complaints resolved within a few days. "
                f"The median response time for the current selection is **{median_rt} days**."
            )

    with t2:
        st.subheader("Median Response Time by Borough")
        plot_borough_bar(df)

        # TODO (IN-CLASS): Add a second view here (e.g., count by borough)
        st.subheader("Complaint Volume by Borough")
        if df.empty:
            st.info("No rows match your filters.")
        else:
            count_df = (
                df.groupby("borough", as_index=False)
                .size()
                .rename(columns={"size": "complaint_count"})
                .sort_values("complaint_count", ascending=False)
            )
            fig = px.bar(
                count_df,
                x="borough",
                y="complaint_count",
                labels={"complaint_count": "Number of Complaints", "borough": "Borough"},
                color="complaint_count",
                color_continuous_scale="Blues",
            )
            fig.update_layout(coloraxis_showscale=False)
            st.plotly_chart(fig, use_container_width=True)

    with t3:
        st.subheader("Filtered Rows")
        st.dataframe(df, use_container_width=True, height=480)

        # TODO (OPTIONAL): Add st.download_button to export filtered rows
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Download filtered data as CSV",
            data=csv,
            file_name="filtered_311_data.csv",
            mime="text/csv",
        )