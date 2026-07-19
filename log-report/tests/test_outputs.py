import json
from pathlib import Path


def test_criterion_1_report_file_exists():
    """Criterion 1: write /app/report.json at the required absolute path."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json was not written"


def test_criterion_2_report_contains_expected_keys():
    """Criterion 2: /app/report.json contains the expected JSON object keys."""
    report = json.loads(Path("/app/report.json").read_text())
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}


def test_criterion_3_report_values_are_correct():
    """Criterion 3: /app/report.json contains the correct parsed values."""
    report = json.loads(Path("/app/report.json").read_text())
    assert report == {"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}
