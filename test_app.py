import pytest
from streamlit.testing.v1.app_test import AppTest

@pytest.fixture()
def app_test():
    """Fixture that prepares the Streamlit app tests"""
    yield AppTest.from_file("app.py").run()

def test_app_starts(app_test):
    """Verify the app starts without errors"""
    assert not app_test.exception

def test_upload_file(app_test):
    """Verify that a CSV or Excel file can be uploaded"""
    # Simulate file upload
    file_uploader = app_test.find_element("file_uploader")
    with open("sample.csv", "rb") as file:
        file_uploader.upload(file)
    assert "Data successfully uploaded!" in app_test.text

def test_remove_duplicates(app_test):
    """Test the removal of duplicates from uploaded data"""
    checkbox = app_test.find_element("checkbox", label="Remove duplicates")
    checkbox.click()
    assert "Duplicates removed!" in app_test.text

def test_drop_na_rows(app_test):
    """Test the removal of NA rows from data"""
    checkbox = app_test.find_element("checkbox", label="Drop NA rows")
    checkbox.click()
    assert "Missing values dropped!" in app_test.text

def test_data_type_conversion(app_test):
    """Test the conversion of data types"""
    app_test.select("col_to_convert").select_option("column_name")  # Replace 'column_name' with actual column name
    app_test.select("new_type").select_option("int")
    button = app_test.find_element("button", key="convert")
    button.click()
    assert "Column converted to int!" in app_test.text

def test_generate_profile_report(app_test):
    """Test the EDA report generation"""
    button = app_test.find_element("button", key="generate_report")
    button.click()
    assert app_test.find_element("iframe")  # Check if the iframe containing the report is present

def test_download_cleaned_data(app_test):
    """Verify that the cleaned data can be downloaded"""
    button = app_test.find_element("button", key="download_cleaned_data")
    button.click()
    assert button.is_downloaded()  # This requires a method or property to check download status

def test_download_report(app_test):
    """Verify that the profile report can be downloaded"""
    button = app_test.find_element("button", key="download_html_report")
    button.click()
    assert button.is_downloaded()  # This method or property needs to be checked for download status

# Add more tests as necessary to cover other parts of your application.
