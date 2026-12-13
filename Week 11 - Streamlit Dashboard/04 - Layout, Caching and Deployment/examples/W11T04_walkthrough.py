# 04 - Layout, Caching and Deployment/W11T04_walkthrough.ipynb

import streamlit as st
import pandas as pd
import time

st.set_page_config(page_title="CST1510")

# 1. Columns, sidebar, tabs, expander
# Put two `st.metric()` calls side by side using `st.columns(2)`.

left, right = st.columns(2)
left.metric("INTRODUCTION TO ARTIFICIAL INTELLIGENCE AND DATA SCIENCE", "CST1440")
right.metric("PROGRAMMING FOR DATA COMMUNICATIONS AND NETWORKS", "CST1510")

# 1b. Page title, and a quick chart
# Add `st.set_page_config(page_title=...)` as the first line of a page of your own, then draw one of its numeric columns with `st.bar_chart()`.

# st.set_page_config(page_title="CST1510")

chart_data = pd.DataFrame(
    {"sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17]}, index = pd.date_range("2026-01-01", periods=10),
)

st.bar_chart(chart_data)

# 1c. Two widgets that look identical need a `key`
# Reproduce the crash on purpose: put two identical `st.button("Click me")` calls on the same page with no `key=`. Read the error Streamlit shows on the page, then fix it by adding a different `key=` to each.

st.button("Click me", key="button1")
st.button("Click me", key="button2")

# 2. `@st.cache_data` — slow work runs once, not on every rerun
# Add your own cached function and confirm it is only slow on its first call.

@st.cache_data
def slow_load():
    return pd.DataFrame({"sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17]}, index = pd.date_range("2026-01-01", periods=10),)

st.dataframe(slow_load())

# 3. Secrets — `st.secrets`, the Streamlit-flavoured version of Week 9's `os.environ`
# Write what your own `.streamlit/secrets.toml` would contain, without actually putting a real key in it.

# API_KEY = "sk-abc123realsecretvalue"

# 4. Deploying — the real steps
# Write a `requirements.txt` for your own project, listing every library you actually import.

# ipykernel
# pandas
# matplotlib
# requests
# bcrypt
# streamlit>=1.28
# openai>=1.0
# pytest

# Topic 4 Challenge
# Take a page you have already built this week and organise it with at least one `st.columns()` and one `st.sidebar` element. Add one `@st.cache_data` function if you do not already have one.

left, right = st.columns(2)
left.metric("INTRODUCTION TO ARTIFICIAL INTELLIGENCE AND DATA SCIENCE", "CST1440")
right.metric("PROGRAMMING FOR DATA COMMUNICATIONS AND NETWORKS", "CST1510")

st.sidebar.title("Fields")
region = st.sidebar.selectbox("Region", ["AI & Data Science", "Cyber Security", "IT"])

@st.cache_data
def slow_load():
    return pd.DataFrame({"sales": [12, 9, 15, 11, 18, 14, 20, 13, 22, 17]}, index = pd.date_range("2026-01-01", periods=10),)

st.dataframe(slow_load())