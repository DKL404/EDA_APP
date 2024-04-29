import numpy as np
import pandas as pd
import streamlit as st
from pandas_profiling import ProfileReport
from pandas_profiling import ProfileReport
from streamlit_pandas_profiling import st_profile_report

# Display a logo from a URL or local path at the top of the sidebar
logo_url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcShyZDON4jp6Q0tTj2CJBqY6JFniuHJh6Iwf816WyI3y19GaffJ0NotGsWNOA6EQuDdFRs&usqp=CAU"
st.sidebar.image(logo_url)  # Adjust to fit 

# Web App Title
st.markdown('''
# **The EDA App**

This app is created in Streamlit using the **pandas-profiling** library.

**Credit:** App built in `Python` + `Streamlit`
''')

# Initialize an empty DataFrame and a None profile report at the start of the script
df = None
pr = None

# Upload data (CSV or Excel)
with st.sidebar.header('1. Upload your data'):
    uploaded_file = st.sidebar.file_uploader("Upload your input CSV or Excel file", type=["csv", "xlsx"])
    if uploaded_file:
        df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith('.csv') else pd.read_excel(uploaded_file)
        st.sidebar.write("Data successfully uploaded!")

# Display a snapshot of the data in the main screen.
if df is not None and not df.empty:
    st.write("### First Records of Uploaded Data", df.head())
    st.write("### Last Records of Uploaded Data", df.tail())

# Data cleaning options
if df is not None and not df.empty:
    with st.sidebar.header('2. Clean your data'):
        if st.sidebar.checkbox('Remove duplicates'):
            df.drop_duplicates(inplace=True)
            st.sidebar.success("Duplicates removed!")
        if st.sidebar.checkbox('Drop NA rows'):
            df.dropna(inplace=True)
            st.sidebar.success("Missing values dropped!")
        if st.sidebar.checkbox('Convert data types'):
            column_to_convert = st.sidebar.selectbox('Select column to convert', df.columns, key='col_to_convert')
            new_type = st.sidebar.selectbox('Select new type', ['datetime', 'float', 'int', 'str'], key='new_type')
            if st.sidebar.button('Convert', key='convert'):
                try:
                    if new_type == 'datetime':
                        df[column_to_convert] = pd.to_datetime(df[column_to_convert], errors='coerce')
                    elif new_type == 'float':
                        df[column_to_convert] = df[column_to_convert].astype(float)
                    elif new_type == 'int':
                        df[column_to_convert] = df[column_to_convert].astype(int)
                    elif new_type == 'str':
                        df[column_to_convert] = df[column_to_convert].astype(str)
                    st.sidebar.success(f"Column '{column_to_convert}' converted to {new_type}!")
                except Exception as e:
                    st.sidebar.error(f"Error converting column: {e}")

# Selecting report type and columns for EDA
if df is not None and not df.empty:
    with st.sidebar.header('3. Customise Report'):
        report_type = st.sidebar.radio('Select Report Type', ['Explorative', 'Minimal'], key='report_type')
        selected_columns = st.sidebar.multiselect('Select Columns for EDA', df.columns, key='selected_columns')
        if selected_columns:
            df = df[selected_columns]

# Generate Profile Report button
if df is not None and not df.empty:
    if st.sidebar.button('Generate Profile Report', key='generate_report'):
        if report_type == 'Explorative':
            pr = ProfileReport(df, explorative=True)
        else:  # This will default to 'Minimal' if no other option is selected
            pr = ProfileReport(df, minimal=True)
        
        # Display the report within the app
        st_profile_report(pr)

# Check if the report has been generated to offer a download
if pr is not None:
    with st.sidebar:
        st.header('***4. Download Report')
        # Generate the HTML report and encode it
        export = pr.to_html()
        # Download button for the report
        st.download_button(
            label="Download Full Report",
            data=export.encode('utf-8'),
            file_name='profile_report.html',
            mime='text/html',
            key='download_html_report'
        )

st.info('Please follow the instructions in the sidebar to customise and generate your EDA Report.')

# Check if the report has been generated to offer a download
if pr is not None:
    with st.sidebar:
        st.header('***4. Download Report')
        # Generate the HTML report and encode it
        export = pr.to_html()
        # Download button for the report
        st.download_button(
            label="Download Full Report",
            data=export.encode('utf-8'),
            file_name='profile_report.html',
            mime='text/html',
            key='download_html_report'
        )

st.info('Please follow the instructions in the sidebar to customise and generate your EDA Report.')