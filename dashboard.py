import streamlit as st
import pandas as pd
from log_parser import parse_log_line
from aggregator import aggregate_logs

st.set_page_config(page_title="Web Log Dashboard", layout="wide")

# DARK THEME
st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
}
h1, h2, h3 {
    color: #ffffff;
}
[data-testid="stMetric"] {
    background-color: #1c1f26;
    padding: 16px;
    border-radius: 12px;
    box-shadow: 0px 0px 10px rgba(0,0,0,0.5);
    color: white;
}
.streamlit-expanderHeader {
    background-color: #1c1f26;
    color: white;
    border-radius: 8px;
}
[data-testid="stDataFrame"] {
    background-color: #1c1f26;
}
</style>
""", unsafe_allow_html=True)

st.title("📊 Web Server Log Analysis Dashboard")

# Objectives
with st.expander("🎯 Project Objectives"):
    st.markdown("""
    **1.** Parse semi-structured web server logs with inconsistent delimiters  
    **2.** Implement chunk-based reading for memory-efficient processing  
    **3.** Aggregate website traffic metrics such as URL hits and status codes  
    **4.** Visualize large-scale log data through an interactive dashboard  
    """)

# Load logs
@st.cache_data
def load_logs(file_path):
    data = []
    with open(file_path, 'r') as file:
        for line in file:
            parsed = parse_log_line(line)
            if parsed:
                data.append(parsed)
    return pd.DataFrame(data)

df = load_logs("logs/server_logs.txt")

# Controls
st.subheader("⚙️ Dashboard Controls")
selected_status = st.multiselect(
    "Select HTTP Status Codes",
    options=df['status'].unique(),
    default=df['status'].unique()
)

filtered_df = df[df['status'].isin(selected_status)]

# Metrics
col1, col2 = st.columns(2)
col1.metric("Total Requests", len(filtered_df))
col2.metric("Unique URLs", filtered_df['url'].nunique())

# Data preview
with st.expander("🔍 View Parsed Log Data"):
    st.dataframe(filtered_df)

# Aggregation
traffic_by_url, status_codes = aggregate_logs(filtered_df)

st.divider()

# Charts
col3, col4 = st.columns(2)

with col3:
    st.subheader("📈 Requests per URL")
    st.bar_chart(traffic_by_url)

with col4:
    st.subheader("📊 Status Code Distribution")
    st.bar_chart(status_codes)
