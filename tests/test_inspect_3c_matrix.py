"""Synthetic regression tests for scripts/inspect_3c_matrix.py."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from inspect_3c_matrix import Matrix, detect_category, detect_orientation, extract_products


class Inspect3CMatrixTests(unittest.TestCase):
    def test_column_oriented_power_bank_matrix(self):
        rows = [
            ["Name", "Anker MagGo 5K", "UGREEN Uno 5K"],
            ["ASIN", "B0TEST0001", "B0TEST0002"],
            ["EU 到手价", "€39.99", "€29.99"],
            ["Battery Capability", "5000mAh Qi2", "5000mAh MagSafe"],
            ["Weight", "110g", "125g"],
            ["尺寸(mm)", "102x70x8.6", "105x68x9.2"],
            ["Size", "compact", "/"],
        ]
        result = extract_products(Matrix(rows=rows, source="fixture.csv"))
        self.assertEqual(result["orientation"], "columns")
        self.assertEqual(result["category_guess"], "power_bank")
        self.assertEqual(result["platforms_detected"], ["Amazon"])
        self.assertEqual(result["product_count"], 2)
        # Duplicate canonical label ("Size" after "尺寸(mm)") is preserved instead of silently overwriting.
        first = result["products"][0]
        self.assertEqual(first["fields"]["dimensions"]["value"], "102x70x8.6")
        self.assertEqual(first["duplicate_fields"][0]["field"], "dimensions")
        self.assertEqual(first["duplicate_fields"][0]["value"], "compact")

    def test_row_oriented_export_auto_detection(self):
        rows = [
            ["Product Name", "Brand", "ASIN", "Price", "Rating", "Monthly Sales", "Features"],
            ["SoundCore Mini", "Anker", "B0SPK0001", "$29.99", "4.7", "3200", "Bluetooth Speaker 15W DSP IPX7"],
            ["Flip Go", "JBL", "B0SPK0002", "$49.99", "4.8", "5100", "Bluetooth Speaker 20W Water Resistance"],
        ]
        self.assertEqual(detect_orientation(rows), "rows")
        result = extract_products(Matrix(rows=rows, source="export.csv"))
        self.assertEqual(result["orientation"], "rows")
        self.assertEqual(result["category_guess"], "bluetooth_speaker")
        self.assertEqual(result["product_count"], 2)
        self.assertEqual(result["products"][0]["product_name"], "SoundCore Mini")
        self.assertEqual(result["products"][0]["fields"]["street_price"]["value"], "$29.99")

    def test_category_detection_avoids_single_letter_false_positive(self):
        # Contains "weight", "white", "new" (all contain 'w') but is earbuds, not a speaker.
        rows = [
            ["Name", "Buds Pro"],
            ["Weight", "45g white new"],
            ["ANC", "48dB 主动降噪"],
            ["Codec", "LDAC TWS Earbuds 充电盒"],
        ]
        self.assertEqual(detect_category(rows), "earbuds_headphones")

        charger_rows = [
            ["Name", "GaN 65W"],
            ["Spec", "氮化镓 充电器 PD3.1 PPS 折叠插脚"],
        ]
        self.assertEqual(detect_category(charger_rows), "charger_adapter")

    def test_cli_out_prints_compact_summary(self):
        script = Path(__file__).resolve().parents[1] / "scripts" / "inspect_3c_matrix.py"
        with tempfile.TemporaryDirectory() as tmp:
            csv_path = Path(tmp) / "sample.csv"
            out_path = Path(tmp) / "out.json"
            with open(csv_path, "w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(["Name", "SKU-1"])
                writer.writerow(["Price", "$19.99"])
            proc = subprocess.run(
                [sys.executable, "-B", str(script), str(csv_path), "--out", str(out_path)],
                check=True,
                capture_output=True,
                encoding="utf-8",
            )
            stdout_payload = json.loads(proc.stdout)
            file_payload = json.loads(out_path.read_text(encoding="utf-8"))
            self.assertNotIn("results", stdout_payload)
            self.assertIn("results", file_payload)
            self.assertEqual(stdout_payload["total_products"], 1)


if __name__ == "__main__":
    unittest.main()
