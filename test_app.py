import pytest
from streamlit.testing.v1.app_test import AppTest
import pandas as pd
import numpy as np

def create_dataframe_with_duplicates():
    """Create a DataFrame containing duplicates."""
    data = {
        'A': [1, 2, 2, 4, 5, 6, 6, 6],
        'B': ['a', 'b', 'b', 'd', 'e', 'f', 'f', 'f'],
        'C': [1.1, 2.2, 2.2, 4.4, 5.5, 6.6, 6.6, 6.6]
    }
    df = pd.DataFrame(data)
    return df

def create_dataframe_with_na():
    """Create a DataFrame containing NA values."""
    data = {
        'A': [1, np.nan, 3, 4, np.nan],
        'B': ['a', 'b', np.nan, 'd', 'e'],
        'C': [1.1, 2.2, np.nan, 4.4, 5.5]
    }
    df = pd.DataFrame(data)
    return df

def create_test_dataframe():
    """Create a test DataFrame with specific types of data for type conversion testing."""
    data = {
        'some_column_name': ['1', '2', '3', 'text', '5'],
        'another_column': [10.1, 20.2, 30.3, 40.4, 50.5]
    }
    df = pd.DataFrame(data)
    return df



@pytest.fixture
def app_test():
    """Prepare and run the Streamlit app for testing."""
    app = AppTest.from_file("app.py")
    app.run()
    return app

def test_app_starts(app_test):
    """Verify the app starts without errors."""
    assert not app_test.exception, "Check if the app has exceptions on startup"

def test_Start_Over(app_test):
    """Verify that the 'Start Over' button resets the app correctly."""
    app_test.button(key="Start Over").click()
    # Check some default state values that should be reset
    assert app_test.session_state.is_new_state_value

def test_upload_file(app_test):
    """Verify that a CSV or Excel file can be uploaded."""
    with open("/workspaces/EDA_APP/Sample.csv", "rb") as file:
        app_test.sidebar.file_uploader("Upload your input CSV or Excel file").upload(file)
    assert "Data successfully uploaded!" in app_test.sidebar.get_text(), "Upload success message not found"

def test_remove_duplicates(app_test):
    """Test the removal of duplicates from uploaded data."""
    # Precondition: Ensure there's a dataframe with duplicates in session state
    app_test.session_state.df = create_dataframe_with_duplicates()
    app_test.run()  # Re-run to reflect session state changes
    
    original_count = len(app_test.session_state.df)
    app_test.sidebar.checkbox(label='Remove duplicates', key='RD').click()
    new_count = len(app_test.session_state.df)
    
    expected_message = f"Duplicates removed! {original_count - new_count} rows dropped"
    assert expected_message in app_test.sidebar.get_text(), "Duplicate removal message not as expected"

def test_drop_na_rows(app_test):
    """Test the removal of NA rows from data."""
    # Setup a dataframe with NA values
    app_test.session_state.df = create_dataframe_with_na()
    app_test.run()
    
    app_test.sidebar.checkbox("Drop NA rows").click()
    assert "Missing values dropped!" in app_test.sidebar.get_text(), "NA removal message not found"

def test_data_type_conversion(app_test):
    """Test the conversion of data types."""
    # Setup a dataframe with a specific column
    app_test.session_state.df = create_test_dataframe()
    app_test.run()

    app_test.sidebar.get("col_to_convert").select_option("some_column_name")
    app_test.sidebar.get("new_type").select_option("int")
    app_test.sidebar.get("button", key="convert").click()

    assert app_test.sidebar.get_text().contains("Column 'some_column_name' converted to int!"), "Data type conversion message not found"

def test_generate_profile_report(app_test):
    """Test the EDA report generation."""
    app_test.sidebar.button(key="generate_report").click()
    assert app_test.main.get("iframe"), "Report iframe not present after generation"

def test_download_cleaned_data(app_test):
    """Verify that the cleaned data can be downloaded."""
    # Assuming the button triggers a downloadable response
    app_test.sidebar.button(key="download_cleaned_data").click()
    assert app_test.sidebar.get("download").exists(), "Download button for cleaned data not functioning"

def test_download_report(app_test):
    """Verify that the profile report can be downloaded."""
    app_test.sidebar.get("button", key="download_html_report").click()
    assert app_test.sidebar.get("download").exists(), "Download button for report not functioning"
