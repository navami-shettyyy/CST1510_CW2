# 02 - Displaying Data and Widgets/W11T02_walkthrough.ipynb

import streamlit as st
import pandas as pd

# 1. `st.dataframe`, `st.table`, `st.metric`
# Build a small DataFrame of your own and display it with `st.dataframe()`.

df1 = pd.DataFrame({
    "name": ["Router-A", "Switch-1", "AP-Lobby"],
    "open_issues": [12, 3, 0],
    "status": ["WARNING", "OK", "OK"],
})

st.dataframe(df1)

# 2. Status messages — colour-coded, instantly readable
# Show a metric for how many rows in your DataFrame are flagged, then pick the right status message based on whether that count is 0.

flagged_count = len(df1[df1["status"] == "WARNING"])
st.metric("Flagged devices", flagged_count)

if flagged_count == 0:
    st.success("All systems normal")
else:
    st.warning("Devices need attention")

# 3. A widget's return value filters the DataFrame
# Add a slider that filters your DataFrame to rows above a chosen numeric threshold.

threshold1 = st.slider("Minimum open issues", 0, 50, 0)
above_threshold1 = df1[df1["open_issues"] >= threshold1]
st.dataframe(above_threshold1)

# 4. A checkbox toggling what's shown
# Add a text input that filters rows by name, case-insensitively.

filter = st.text_input("Filter by name")
if filter:
    filtered = df1[df1["name"].str.contains(filter, case=False, na=False)]
else:
    filtered = df1
st.dataframe(filtered)

# 5. More widgets and a chart: `multiselect`, `number_input`, `line_chart`
# Run `examples/03_more_widgets_and_charts.py`. Add a `st.bar_chart` of the total sales per city (`filtered.groupby("city")["sales"].sum()`).

df2 = pd.DataFrame({
    "day": pd.date_range("2026-01-01", periods=10),
    "city": ["Leeds", "York"] * 5,
    "sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17],
})

st.title("Sales")

cities = sorted(df2["city"].unique())
chosen = st.multiselect("Cities", cities, default=cities)
minimum = st.number_input("Minimum sales", min_value=0, value=0, step=1)

filtered = df2[df2["city"].isin(chosen) & (df2["sales"] >= minimum)]
st.metric("Rows shown", len(filtered))

if filtered.empty:
    st.warning("No rows match these filters.")
else:
    st.line_chart(filtered.set_index("day")["sales"])
    st.bar_chart(filtered.groupby("city")["sales"].sum())
    st.dataframe(filtered, hide_index=True)

# Topic 2 Challenge
# Combine a `selectbox` and a `slider` into one filter over the same DataFrame, and show a `st.metric()` of how many rows matched both conditions.

options = ["all"] + sorted(df1["status"].unique())
chosen_status = st.selectbox("Status", options)
threshold2 = st.slider("Number of open issues", 0, 50, 0)

if chosen_status == "All":
    filtered = df1[df1["open_issues"] >= threshold2]
else:
    filtered = df1[(df1["status"] == chosen_status) & (df1["open_issues"] >= threshold2)]

st.metric("Matching rows", len(filtered))
st.dataframe(filtered)
