import streamlit as st

st.title("Situation-Aware AI Agent")
situation = st.selectbox("What are you about to do?", ["Ordering Food", "Booking Flight"])
if st.button("Check Before I Pay"):
    st.warning("You may lose ₹120 if you don't use your Visa benefit.")
