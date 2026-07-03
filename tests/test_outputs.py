import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
EXPECTED_REPORT = {
    "total_requests": 6,
    "unique_ips": 3,
    "top_path": "/index.html",
}


def load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    try:
        return json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError(f"report.json is not valid JSON: {exc}") from exc


def test_total_requests():
    """Success criterion 1: total_requests counts non-empty access-log entries."""
    report = load_report()
    assert report.get("total_requests") == EXPECTED_REPORT["total_requests"]
    assert isinstance(report["total_requests"], int), (
        "total_requests must be an integer"
    )


def test_unique_ips():
    """Success criterion 2: unique_ips counts distinct client IP addresses."""
    report = load_report()
    assert report.get("unique_ips") == EXPECTED_REPORT["unique_ips"]
    assert isinstance(report["unique_ips"], int), "unique_ips must be an integer"


def test_top_path():
    """Success criterion 3: top_path is the most frequently requested path."""
    report = load_report()
    assert report.get("top_path") == EXPECTED_REPORT["top_path"]
    assert isinstance(report["top_path"], str), "top_path must be a string"


def test_report_json_object_and_types():
    """Success criterion 4: report.json is a valid JSON object with typed fields."""
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert isinstance(report.get("total_requests"), int)
    assert isinstance(report.get("unique_ips"), int)
    assert isinstance(report.get("top_path"), str)


def test_no_extra_keys_or_nested_structures():
    """Success criterion 5: report.json has no extra keys or nested structures."""
    report = load_report()
    assert set(report) == set(EXPECTED_REPORT)
    assert all(not isinstance(value, (dict, list)) for value in report.values())
