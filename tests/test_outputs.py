import json
import re
from collections import Counter
from pathlib import Path

REPORT = Path("/app/report.json")
LOG = Path("/app/access.log")


def _parse_log():
    """Parse the access log to derive expected values."""
    paths, ips, total = Counter(), set(), 0
    with open(LOG) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
    return total, len(ips), paths.most_common(1)[0][0]


EXPECTED_TOTAL, EXPECTED_UNIQUE_IPS, EXPECTED_TOP_PATH = _parse_log()


def test_criterion_1_report_exists_and_valid_json():
    """Criterion 1: The file /app/report.json exists and is valid JSON."""
    assert REPORT.exists(), "report.json not found at /app/report.json"
    data = json.loads(REPORT.read_text())
    assert isinstance(data, dict), "report.json must be a JSON object"
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"Missing required key: {key}"


def test_criterion_2_total_requests():
    """Criterion 2: total_requests is the correct count of non-empty lines."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == EXPECTED_TOTAL, (
        f"total_requests: expected {EXPECTED_TOTAL}, got {data['total_requests']}"
    )


def test_criterion_3_unique_ips():
    """Criterion 3: unique_ips is the correct count of distinct IP addresses."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, got {data['unique_ips']}"
    )


def test_criterion_4_top_path():
    """Criterion 4: top_path is the request path with the most occurrences."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH}, got {data['top_path']}"
    )
