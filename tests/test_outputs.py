import json
from pathlib import Path
import pytest


REPORT = Path("/app/report.json")


def test_report_exists():
    """The agent produced a report file."""
    assert REPORT.exists(), "report.json not found at /app/report.json"


def test_report_is_valid_json():
    """The report file is valid JSON."""
    try:
        with open(REPORT) as f:
            json.load(f)
    except (json.JSONDecodeError, ValueError) as exc:
        pytest.fail(f"report.json is not valid JSON: {exc}")


def test_report_has_required_keys():
    """The report contains all three required keys."""
    with open(REPORT) as f:
        data = json.load(f)
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"missing required key: {key}"


def test_total_requests():
    """total_requests equals the number of non-empty lines in access.log."""
    with open(REPORT) as f:
        data = json.load(f)
    assert data["total_requests"] == 6, (
        f"expected total_requests=6, got {data['total_requests']}"
    )


def test_unique_ips():
    """unique_ips equals the count of distinct source IPs."""
    with open(REPORT) as f:
        data = json.load(f)
    assert data["unique_ips"] == 3, (
        f"expected unique_ips=3, got {data['unique_ips']}"
    )


def test_top_path():
    """top_path equals the most frequently requested path."""
    with open(REPORT) as f:
        data = json.load(f)
    assert data["top_path"] == "/index.html", (
        f"expected top_path='/index.html', got {data['top_path']}"
    )
