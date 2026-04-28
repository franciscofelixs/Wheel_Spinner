import streamlit as st
import random

st.set_page_config(page_title="Pitch Me Order", page_icon="🎯", layout="centered")

# ------------------------------
# Initial Data
# ------------------------------
INITIAL_NAMES = [
    "Francisco Felix Soto",
    "Daniel Minichetti",
    "Caitlin Driscoll",
    "Tomas Araya",
    "Nadeem Akram",
    "Jeff Hector",
]

# ------------------------------
# Session State Setup
# ------------------------------
if "remaining" not in st.session_state:
    st.session_state.remaining = INITIAL_NAMES.copy()

if "pitch_order" not in st.session_state:
    st.session_state.pitch_order = []

# ------------------------------
# App UI
# ------------------------------
st.title("🎯 Pitch Me Order")

st.markdown(
    """
    Use this app to determine the **weekly pitch order**.
    Each spin selects the next person and removes them from the pool.
    """
)

# ------------------------------
# Spin Logic
# ------------------------------
if st.session_state.remaining:
    if st.button("🎡 Spin the Wheel"):
        selected = random.choice(st.session_state.remaining)
        st.session_state.remaining.remove(selected)
        st.session_state.pitch_order.append(selected)

        st.success(f"✅ Selected: **{selected}**")
else:
    st.success("🎉 All pitches have been ordered!")

# ------------------------------
# Display Results
# ------------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("✅ Pitch Order")
    if st.session_state.pitch_order:
        for i, name in enumerate(st.session_state.pitch_order, start=1):
            st.write(f"{i}. {name}")
    else:
        st.caption("No selections yet.")

with col2:
    st.subheader("⏳ Remaining")
    if st.session_state.remaining:
        for name in st.session_state.remaining:
            st.write(f"- {name}")
    else:
        st.caption("No one remaining.")

# ------------------------------
# Weekly Reset
# ------------------------------
st.divider()
if st.button("🔄 Reset Week"):
    st.session_state.remaining = INITIAL_NAMES.copy()
    st.session_state.pitch_order = []
    st.success("Week has been reset.")