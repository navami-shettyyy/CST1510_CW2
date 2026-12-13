# 01 - Your First App/W11T01_walkthrough.ipynb

import streamlit as st

# 1. `st.title`, `st.write` — the basics
# In `examples/01_your_first_app.py`, add your own title and two `st.write()` calls, then run it with `streamlit run`.

st.title("Middlesex University Dubai")

st.write("BSc Artificial Intelligence and Data Science")
st.write("CST1510 - Programming for Data Communication and Networks")

# 2. Every `st.` call draws one element, top to bottom
# Predict, then check: what order do three `st.write()` calls appear in on the page?

# In streamlit, every st.write() command is executed sequentially from top to bottom. Each command draws and adds one more element to the web page, in the order the code is executed.

# 3. The rerun model — the one idea the rest of the week depends on
# Add a `st.slider()` and a `st.write()` showing its value — move it and watch the whole page redraw.

count = st.slider("Slider", 10, 65, 10, 20)
st.write(f"Slider is at {count}")

# 4. The catch: plain variables reset on every rerun
# In `examples/02_widgets_and_reruns.py`, add a second counter that decreases, using its own `session_state` key.

if "decrement_count" not in st.session_state:
    st.session_state.decrement_count = 10

if st.button("Decrease one"):
    st.session_state.decrement_count -= 1

st.write("Decreasing counter:", st.session_state.decrement_count)

# Topic 1 Challenge
# Build a page with a text input, a button, and a `session_state` counter that increases every time the button is clicked — the input's current value should still show correctly after each click.

name = st.text_input("Your name")

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total clicks:", st.session_state.count)