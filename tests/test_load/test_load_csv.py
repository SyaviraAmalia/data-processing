# test_load_csv.py (Fixed version)
import unittest
import pandas as pd
import os
import tempfile
import sys

# Add the parent directory to sys.path to find utils module
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.load import load_data

class TestLoad(unittest.TestCase):

    def setUp(self):
        # Setup file sementara untuk pengujian
        self.temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".csv")
        self.filename = self.temp_file.name
        self.temp_file.close()
        # Remove the temp file so we can test file creation
        if os.path.exists(self.filename):
            os.remove(self.filename)

    def tearDown(self):
        # Hapus file setelah pengujian selesai
        if os.path.exists(self.filename):
            os.remove(self.filename)

    def test_load_data_success(self):
        # Menguji apakah data berhasil disimpan ke file CSV
        data = {
            "Title": ["Product A"],
            "Price": [160000],
            "Rating": [4.5],
            "Colors": [3],
            "Size": ["M"],
            "Gender": ["Unisex"]
        }
        df = pd.DataFrame(data)

        load_data(df, self.filename)
        
        self.assertTrue(os.path.exists(self.filename))

        df_loaded = pd.read_csv(self.filename)
        pd.testing.assert_frame_equal(df, df_loaded, check_dtype=False)

    def test_load_data_empty_dataframe(self):
        # Menguji apakah function menangani dataframe kosong dengan benar
        df = pd.DataFrame()
        # This should not raise an exception and should print a message
        load_data(df, self.filename)
        # File should not be created for empty dataframe
        self.assertFalse(os.path.exists(self.filename))

    def test_load_data_failure(self):
        # Menguji apakah exception ditangani dengan benar jika path tidak valid
        data = {
            "Title": ["Product A"],
            "Price": [160000],
            "Rating": [4.5],
            "Colors": [3],
            "Size": ["M"],
            "Gender": ["Unisex"]
        }
        df = pd.DataFrame(data)

        invalid_filename = "/invalid_path/test_fashion_data.csv"

        with self.assertRaises(Exception):
            load_data(df, invalid_filename)

if __name__ == "__main__":
    unittest.main()