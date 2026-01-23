import streamlit as st
import pandas as pd
import time
from datetime import timedelta, datetime
from data_utils import *

# Set page config
st.set_page_config(page_title="YouTube Channel Dashboard", layout="wide")

# Display logo
st.logo(image="images/streamlit-logo-primary-colormark-lighttext.png", 
        icon_image="images/streamlit-mark-color.png")
# Title
st.title("YouTube Channel Dashboard")

# Upload file section
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

# Download sample file
with open("example_data.csv", "rb") as file:
    st.download_button(
        label="Download Sample File",
        data=file,
        file_name="sample_data.csv",
        mime="text/csv"
    )

# Handle file upload
df = None
if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        if check_file_format(df):
            df['DATE'] = pd.to_datetime(df['DATE'])
            df['NET_SUBSCRIBERS'] = df['SUBSCRIBERS_GAINED'] - df['SUBSCRIBERS_LOST']
            # Simulate processing time
            placeholder = st.empty()
            placeholder.info("Processing data, please wait...")
            time.sleep(2)
            placeholder.empty()
        else:
            st.error("Invalid file format. Please ensure the CSV contains the required columns: DATE, VIEWS, WATCH_HOURS, SUBSCRIBERS_GAINED, SUBSCRIBERS_LOST, LIKES, COMMENTS, SHARES.")
            df = None
    except Exception as e:
        st.error(f"Error reading file: {e}")
        df = None

# Only show settings and charts if df is loaded
if df is not None:
    # LEFT SIDE BAR
    with st.sidebar:
        st.header("⚙️ Settings")

        max_date = df['DATE'].max().date()
        default_start_date = max_date - timedelta(days=365)  # Show a year by default
        default_end_date = max_date
        start_date = st.date_input("Start date:", default_start_date, min_value=df['DATE'].min().date(), max_value=max_date)
        end_date = st.date_input("End date:", default_end_date, min_value=df['DATE'].min().date(), max_value=max_date)

        # ensure start_date is before end_date
        if start_date > end_date:
            st.error("Error: End date must fall after start date.")
            df = None
            st.stop()

        time_frame = st.selectbox("Select time frame:", ("Daily", "Weekly", "Monthly", "Quarterly"))
        chart_type = st.selectbox("Select a chart type:", ("Bar", "Area", "Line"))

    # END LEFT SIDE BAR

    # MAIN CONTENT

    # DataFrame display
    with st.expander('Uploaded Data', True):
        st.dataframe(df)

    # Prepare data based on selected time frame
    if time_frame == 'Daily':
        df_display = df.set_index('DATE')
    elif time_frame == 'Weekly':
        df_display = get_weekly_data(df)
    elif time_frame == 'Monthly':
        df_display = get_monthly_data(df)
    elif time_frame == 'Quarterly':
        df_display = get_quarterly_data(df)

    # Display Key Metrics for All-Time
    st.subheader("All-Time Statistics")
    metrics = [
        ("Total Subscribers", "NET_SUBSCRIBERS", '#29b5e8'),
        ("Total Views", "VIEWS", '#FF9F36'),
        ("Total Watch Hours", "WATCH_HOURS", '#D45B90'),
        ("Total Likes", "LIKES", '#7D44CF')
    ]

    cols = st.columns(4)
    for col, (title, column, color) in zip(cols, metrics):
        total_value = df[column].sum()
        display_metric(chart_type, col, title, total_value, df_display, column, color, time_frame)


    # Display Metrics for Selected Duration
    st.subheader("Selected Duration Statistics")
    selected_duration_metrics = [
        ("Subscribers", "NET_SUBSCRIBERS", '#29b5e8'),
        ("Views", "VIEWS", '#FF9F36'),
        ("Watch Hours", "WATCH_HOURS", '#D45B90'),
        ("Likes", "LIKES", '#7D44CF')
    ]

    # Filter df_display based on selected date range
    if time_frame == 'Quarterly':
        start_quarter = custom_quarter(start_date)
        end_quarter = custom_quarter(end_date)
        mask = (df_display.index >= start_quarter) & (df_display.index <= end_quarter)
    else:
        mask = (df_display.index >= pd.Timestamp(start_date)) & (df_display.index <= pd.Timestamp(end_date))
    df_filtered = df_display.loc[mask]

    cols = st.columns(4)
    for col, (title, column, color) in zip(cols, selected_duration_metrics):
        display_metric(chart_type, col, title, df_filtered[column].sum(), df_filtered, column, color, time_frame)

    # END MAIN CONTENT
else:
    st.info("Please upload a valid CSV file to proceed.")
    st.stop()