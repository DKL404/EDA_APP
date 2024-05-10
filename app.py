import numpy as np
import pandas as pd
import streamlit as st
from ydata_profiling import ProfileReport
from streamlit_pandas_profiling import st_profile_report

# Display a logo from a URL or local path at the top of the sidebar
logo_url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcShyZDON4jp6Q0tTj2CJBqY6JFniuHJh6Iwf816WyI3y19GaffJ0NotGsWNOA6EQuDdFRs&usqp=CAU"
st.sidebar.image(logo_url)  # Adjust to fit 

# Web App Title
st.markdown('''
# **The Auto EDA App**

This experimental application has been created to automate and simplify Exploratory Data Analysis (EDA). 
It utilises the **ydata-profiling** library and has been built using Streamlit in Python.

**Credit:** App built in `Python` + `Streamlit`
''')

# Refresh Button Text
st.markdown('''
❔ If you want to reset the session at any point you use the **`Start Over`** button below 🔽
''')

# Reset page option
if st.button('Start Over', key='Start Over'):
    # Clear session state
    st.session_state.clear()
    # Reload the page
    st.experimental_rerun()

# Initialise an empty DataFrame and a None profile report at the start of the script
if 'df' not in st.session_state:
    st.session_state.df = pd.DataFrame()

pr = None

# Upload data (CSV or Excel)
with st.sidebar.header('1. Upload your data'):
    uploaded_file = st.sidebar.file_uploader("Upload your input CSV or Excel file", type=["csv", "xlsx"])
    if uploaded_file:
        # Assigning the uploaded file to session state
        st.session_state.df = pd.read_csv(uploaded_file) if uploaded_file.name.endswith('.csv') else pd.read_excel(uploaded_file)
        st.sidebar.text("Data successfully uploaded!")  # Indicate successful upload

# Data cleaning options
if st.session_state.df is not None and not st.session_state.df.empty:
    with st.sidebar.header('2. Clean your data'):
        # Remove duplicates
        if st.sidebar.checkbox(label='Remove duplicates', key='RD'):
            original_count = len(st.session_state.df)
            st.session_state.df.drop_duplicates(inplace=True)
            new_count = len(st.session_state.df)
            st.sidebar.success(f"Duplicates removed! {original_count - new_count} rows dropped")

        # Drop NA rows
        if st.sidebar.checkbox('Drop NA rows'):
            original_count = len(st.session_state.df)
            st.session_state.df.dropna(inplace=True)
            new_count = len(st.session_state.df)
            st.sidebar.success(f"Missing values dropped! {original_count - new_count} rows dropped")

        # Convert data types
        if st.sidebar.checkbox('Convert data types'):
            column_to_convert = st.sidebar.selectbox('Select column to convert', st.session_state.df.columns, key='col_to_convert')
            new_type = st.sidebar.selectbox('Select new type', ['datetime', 'float', 'int', 'str'], key='new_type')
            if st.sidebar.button('Convert', key='convert'):
                try:
                    st.session_state.df[column_to_convert] = st.session_state.df[column_to_convert].astype(new_type)
                    st.sidebar.success(f"Column '{column_to_convert}' converted to {new_type}!")
                except Exception as e:
                    st.sidebar.error(f"Error converting column: {e}")

# Display a snapshot of the data in the main screen.
if st.session_state.df is not None and not st.session_state.df.empty:
    st.write("### First Records of Uploaded Data", st.session_state.df.head())
    st.write("### Last Records of Uploaded Data", st.session_state.df.tail())

# Selecting report type and columns for EDA
if st.session_state.df is not None and not st.session_state.df.empty:
    with st.sidebar.header('3. Customise Report'):
        report_type = st.sidebar.radio('Select Report Type', ['Explorative', 'Minimal'], key='report_type')
        selected_columns = st.sidebar.multiselect('Select Columns for EDA', st.session_state.df.columns, key='selected_columns')
        if selected_columns:
            st.session_state.df = st.session_state.df[selected_columns]

# Generate Profile Report button
if st.session_state.df is not None and not st.session_state.df.empty:
    st.sidebar.header('4. Generate Profile Report')
    if st.sidebar.button('Generate Profile Report', key='generate_report'):
        with st.spinner('Generating the profile report...'):
            if report_type == 'Explorative':
                pr = ProfileReport(st.session_state.df, explorative=True)
            else:  # This will default to 'Minimal' if no other option is selected
                pr = ProfileReport(st.session_state.df, minimal=True)
        
        # Display the report within the app
        st_profile_report(pr)

# Check if the report has been generated to offer a download
if pr is not None:
    with st.sidebar:
        st.header('5. Download Report')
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

# Check if the user has performed any cleaning steps and the DataFrame is not empty
if st.session_state.df is not None and not st.session_state.df.empty:
    with st.sidebar:
        st.header('6. Download Cleaned Data')
        # Generate CSV file from cleaned DataFrame and encode it
        cleaned_data = st.session_state.df.to_csv(index=False).encode('utf-8')
        # Download button for the cleaned data
        st.download_button(
            label="Download Cleaned Data",
            data=cleaned_data,
            file_name='cleaned_data.csv',
            mime='text/csv',
            key='download_cleaned_data'
        )

# List of tuples with resource names and URLs
resources = [
    ("🐼 Pandas Documentation", "https://pandas.pydata.org/pandas-docs/stable/"),
    ("📘 Streamlit Documentation", "https://docs.streamlit.io/"),
    ("📈 YDATA Profiling", "https://github.com/pandas-profiling/pandas-profiling"),
    ("📚 Auto EDA APP USER Guide", "https://github.com/DKL404/Resources/blob/a74be5e13d27a48f17096a77ee2db1662c41f482/EDA%20App%20User%20Guide.pdf"),
    ("![pokemon](https://cdn.emojidex.com/emoji/seal/pokemon.png "pokemon" Pokemon Data Set, "https://github.com/DKL404/Datasets/blob/6ae16b0222124251c7b695cfe70cedf2e4adbd0b/Pokemon.csv"),
    ("🎬 Netflix Title Data Set", "https://github.com/DKL404/Datasets/blob/6ae16b0222124251c7b695cfe70cedf2e4adbd0b/netflix_titles.csv"),
    ("💾 More Datasets!, "https://github.com/DKL404/Datasets/tree/main"),
    ("Github Repo for EDA App, "https://github.com/DKL404/EDA_APP")
    
]

# Sidebar Header and links
st.sidebar.header("Useful Resources:")
for name, url in resources:
    st.sidebar.markdown(f"[{name}]({url})", unsafe_allow_html=True)



