import pandas as pd
import streamlit as st
import plotly.express as px

# Load the data
df = pd.read_csv('sleep.csv')

# Set page config
st.set_page_config(page_title="Sleep Dashboard", layout="wide")
st.title("😴 Sleep Data Dashboard")

# --- Sidebar ---
st.sidebar.title("📂 Dashboard Filters")
st.sidebar.image('sleep-analysis-isometric-composition-on-blue-grey-background-with-chart-man-during-night-dream-vector-illustration-2EJ6XYX.jpg')
st.sidebar.title("📊 Filter for Bar Chart")

# Filter for bar chart (categorical)
bar_filter = st.sidebar.selectbox(
    "Group Sleep Duration By (Bar Chart):",
    options=['Occupation', 'Gender', 'BMI Category', 'Sleep Disorder']
)

st.sidebar.title("📉 Filter for Scatter Plot")
# Numeric columns for scatter plot
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
if 'Person ID' in numeric_cols:
    numeric_cols.remove('Person ID')  # Not meaningful
scatter_xaxis = st.sidebar.selectbox(
    "X-Axis for Scatter Plot (Numeric):",
    options=numeric_cols
)

# --- Dataset Preview ---
st.write("Dataset Shape:", df.shape)
st.dataframe(df.head())

# --- Pie Chart: Distribution by Sleep Disorder ---
st.subheader("Pie Chart: Distribution by Sleep Disorder")
disorder_counts = df['Sleep Disorder'].value_counts().reset_index()
disorder_counts.columns = ['Sleep Disorder', 'Count']
fig_pie = px.pie(disorder_counts, names='Sleep Disorder', values='Count', 
                 title="Sleep Disorder Distribution")
st.plotly_chart(fig_pie, use_container_width=True)

# --- Bar Chart: Average Sleep Duration by selected filter ---
st.subheader(f"Bar Chart: Average Sleep Duration by {bar_filter}")
if bar_filter in df.columns:
    grouped_sleep = df.groupby(bar_filter)['Sleep Duration'].mean().reset_index().sort_values(by='Sleep Duration', ascending=False)
    fig_bar = px.bar(grouped_sleep, x=bar_filter, y='Sleep Duration', text='Sleep Duration',
                     title=f"Average Sleep Duration by {bar_filter}")
    fig_bar.update_traces(texttemplate='%{text:.2f}', textposition='outside')
    fig_bar.update_layout(yaxis=dict(visible=True))
    st.plotly_chart(fig_bar, use_container_width=True)
else:
    st.warning(f"{bar_filter} not found in data.")

# --- Scatter Plot: [Selected Numeric Column] vs Sleep Duration ---
st.subheader(f"Scatter Plot: {scatter_xaxis} vs Sleep Duration")
fig_scatter = px.scatter(
    df,
    x=scatter_xaxis,
    y='Sleep Duration',
    color='Gender',
    title=f"{scatter_xaxis} vs Sleep Duration"
)
fig_scatter.update_layout(
    xaxis_title=scatter_xaxis,
    yaxis_title="Sleep Duration"
)
st.plotly_chart(fig_scatter, use_container_width=True)
