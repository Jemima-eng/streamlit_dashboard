import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="Software Project Dashboard",
    layout="wide"
)

# Dashboard title
st.title("Software Project Dashboard")

# Software project data
data = {
    "Project": ["Geora", "JobLink", "Zabbix", "TaskTracker", "BAZANE"],
    "Main Language": ["Java", "Python", "PHP", "Python", "Java"],
    "Status": ["Ongoing", "Completed", "Ongoing", "Pending", "Completed"]
}

# Create DataFrame
df = pd.DataFrame(data)

# Sidebar filter
st.sidebar.header("Project Filter")

selected_language = st.sidebar.selectbox(
    "Select Main Language",
    ["All"] + list(df["Main Language"].unique())
)

# Filter the data
if selected_language == "All":
    filtered_df = df
else:
    filtered_df = df[df["Main Language"] == selected_language]

# Display dataframe
st.dataframe(filtered_df)
