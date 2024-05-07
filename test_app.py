import pytest
from streamlit.testing.v1.app_test import AppTest

@pytest.fixture
def app_test():
    """Fixture that prepares the Streamlit app tests."""
    yield AppTest.from_file("app.py").run()

def test_app_starts(app_test):
    """Verify the app starts without errors."""
    assert not app_test.exception

def test_Start_Over(app_test):
    """Verify that the start over button resets the page."""
    button = app_test.button(key="Start Over")
    button.click()
    # Implement a relevant assertion here. For example:
    assert app_test.session_state.is_new_state_value  # This should check the state reset condition


def test_upload_file(app_test):
    """Verify that a CSV or Excel file can be uploaded."""
    file_uploader = app_test.file_uploader
    with open("/workspaces/EDA_APP/Sample.csv", "rb") as file:
        file_uploader.upload(file)
    assert "Data successfully uploaded!" in app_test.text

def test_remove_duplicates(app_test):
    """Test the removal of duplicates from uploaded data."""
    checkbox = app_test.checkbox(key="Remove duplicates")
    checkbox.click()
    assert "Duplicates removed!" in app_test.text

def test_drop_na_rows(app_test):
    """Test the removal of NA rows from data."""
    checkbox = app_test.checkbox("Drop NA rows")
    checkbox.click()
    assert "Missing values dropped!" in app_test.text

def test_data_type_conversion(app_test):
    """Test the conversion of data types."""
    app_test.get("col_to_convert").select_option("column_name")  # Replace 'column_name' with actual column name
    app_test.get("new_type").select_option("int")
    button = app_test.get("button", key="convert")
    button.click()
    assert "Column converted to int!" in app_test.text

def test_generate_profile_report(app_test):
    """Test the EDA report generation."""
    button = app_test.button(key="generate_report")
    button.click()
    assert app_test.get("iframe")  # Check if the iframe containing the report is present

def test_download_cleaned_data(app_test):
    """Verify that the cleaned data can be downloaded."""
    button = app_test.button(key="download_cleaned_data")
    button.click()
    # assert button.is_downloaded()  # Implement or change this method as required

def test_download_report(app_test):
    """Verify that the profile report can be downloaded."""
    button = app_test.get("button", "download_html_report")
    button.click()
    # assert button.is_downloaded()  # Implement or change this method as required
