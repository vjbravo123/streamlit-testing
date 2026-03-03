import streamlit as st
import pandas as pd
import numpy as np

# Page config
st.set_page_config(
    page_title="My Streamlit Dashboard",
    page_icon="🚀",
    layout="wide"
)

# Title
st.title("🚀 Vivek Joshi's first Dashboard")
st.write("Built with Python + Streamlit")

# Sidebar
st.sidebar.header("User Controls 🎛️")
name = st.sidebar.text_input("Enter your name")
age = st.sidebar.slider("Select your age", 10, 60, 25)
show_data = st.sidebar.checkbox("Show Sample Data")

# Greeting Section
if name:
    st.success(f"Welcome {name}! 🎉 You are {age} years old.")

# Divider
st.divider()

# Columns Layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Random Data Chart")
    data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=["A", "B", "C"]
    )
    st.line_chart(data)

with col2:
    st.subheader("📋 Sample Table")
    df = pd.DataFrame({
        "Name": ["Alice", "Bob", "Charlie"],
        "Score": [85, 92, 78]
    })
    st.dataframe(df)

# Optional Data Section
if show_data:
    st.subheader("🔍 Full Random Dataset")
    st.write(data)

# Button Interaction
if st.button("Click Me 😎"):
    st.balloons()
    st.info("Button Clicked Successfully!")

# Footer
st.markdown("---")
st.caption("Made with ❤️ using Streamlit")