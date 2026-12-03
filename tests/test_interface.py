###
## cluster_maker
## Test suite for interface.py
###
## !!! DO NOT MODIFY this file manually !!!
###

import unittest
import tempfile
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from cluster_maker.interface import run_clustering


class TestInterface(unittest.TestCase):

    def setUp(self):
        """Prepare a temporary dataset before each test."""

        self.temp_dir = tempfile.TemporaryDirectory()
        self.input_file = Path(self.temp_dir.name) / "input_data.csv"
        self.output_file = Path(self.temp_dir.name) / "clustered_data.csv"

        df = pd.DataFrame({
            "x": [10, 100, 12, 102, 14, 104],
            "y": [1, 20, 2, 21, 3, 22]
        })

        df.to_csv(self.input_file, index=False)

    def tearDown(self):
        """Close figures and remove temporary files."""

        plt.close("all")
        self.temp_dir.cleanup()

    #def test_standardised_centroids(self):
    def test_01(self):
        #"""Check the numerical properties of standardised centroids."""

        result = run_clustering(
            input_path=str(self.input_file),
            feature_cols=["x", "y"],
            algorithm="sklearn_kmeans",
            k=2,
            standardise=True,
            random_state=42
        )

        centroids = result["centroids"]

        np.testing.assert_allclose(
            centroids.mean(axis=0),
            np.zeros(2),
            atol=1e-8
        )

        self.assertTrue(np.all(np.abs(centroids) < 1.1))

    #def test_cluster_label_consistency(self):
    def test_02(self):
        #"""Check consistency between cluster labels and labelled data."""

        result = run_clustering(
            input_path=str(self.input_file),
            feature_cols=["x", "y"],
            algorithm="sklearn_kmeans",
            k=2,
            standardise=False,
            random_state=42
        )

        np.testing.assert_array_equal(
            result["data"]["cluster"].to_numpy(),
            result["labels"]
        )

    #def test_export_delimiter(self):
    def test_03(self):
        #"""Check the format of the exported CSV file."""

        run_clustering(
            input_path=str(self.input_file),
            feature_cols=["x", "y"],
            algorithm="sklearn_kmeans",
            k=2,
            standardise=False,
            output_path=str(self.output_file),
            random_state=42
        )

        with open(self.output_file, "r", encoding="utf-8") as file:
            sample = file.read()

        dialect = csv.Sniffer().sniff(sample, delimiters=",;")

        self.assertEqual(dialect.delimiter, ",")

    #def test_export_columns(self):
    def test_04(self):
        #"""Check the structure of the exported data."""

        run_clustering(
            input_path=str(self.input_file),
            feature_cols=["x", "y"],
            algorithm="sklearn_kmeans",
            k=2,
            standardise=False,
            output_path=str(self.output_file),
            random_state=42
        )

        with open(self.output_file, "r", encoding="utf-8") as file:
            sample = file.read()

        dialect = csv.Sniffer().sniff(sample, delimiters=",;")

        df = pd.read_csv(self.output_file, sep=dialect.delimiter)

        self.assertEqual(df.columns.tolist(), ["x", "y", "cluster"])


if __name__ == "__main__":
    unittest.main(verbosity=2)