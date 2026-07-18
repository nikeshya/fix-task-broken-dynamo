import json
from pathlib import Path
import pytest

REPORT = Path("/app/report.json")

def test_report_exists_and_valid_json():
    """1. The file /app/report.json exists and is valid JSON."""
    assert REPORT.exists(), "report.json not found"
    try:
        with open(REPORT) as f:
            json.load(f)
    except Exception as e:
        pytest.fail(f"report.json is not valid JSON: {e}")

def test_total_requests():
    """2. The JSON contains a total_requests key with integer value equal to the number of non-empty log lines."""
    with open(REPORT) as f:
        data = json.load(f)
    assert "total_requests" in data, "Missing total_requests"
    assert data["total_requests"] == 6, f"Expected total_requests=6, got {data['total_requests']}"

def test_unique_ips():
    """3. The JSON contains a unique_ips key with integer value equal to the count of distinct source IPs."""
    with open(REPORT) as f:
        data = json.load(f)
    assert "unique_ips" in data, "Missing unique_ips"
    assert data["unique_ips"] == 3, f"Expected unique_ips=3, got {data['unique_ips']}"

def test_top_path():
    """4. The JSON contains a top_path key with string value equal to the most-requested path."""
    with open(REPORT) as f:
        data = json.load(f)
    assert "top_path" in data, "Missing top_path"
    assert data["top_path"] == "/index.html", f"Expected top_path='/index.html', got {data['top_path']}"
