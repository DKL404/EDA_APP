import unittest
from unittest.mock import patch, MagicMock
import app

class TestStreamlitApp(unittest.TestCase):

    @patch('streamlit.file_uploader')
    @patch('pandas.read_csv')
    @patch('streamlit.session_state', new_callable=dict)
    def test_file_upload_and_cleaning(self, mock_session_state, mock_read_csv, mock_file_uploader):
        # Setup mocks
        mock_file = MagicMock()
        mock_file_uploader.return_value = mock_file
        mock_file.name = 'test.csv'
        mock_read_csv.return_value = pd.DataFrame({
            'A': [1, 1, 2, 2, 3],
            'B': [None, 2, 3, 4, 5]
        })

        # Assume 'Remove duplicates' and 'Drop NA rows' checkboxes are checked
        with patch('streamlit.sidebar.checkbox', side_effect=[True, True]):
            # Run the relevant part of your app script
            my_streamlit_app.some_function_handling_upload_and_cleaning()

            # Check the results
            self.assertEqual(len(mock_session_state['df']), 3)  # Check if duplicates and NAs are removed correctly

if __name__ == '__main__':
    unittest.main()
