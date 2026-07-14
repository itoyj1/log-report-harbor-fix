import json
import re
from collections import Counter
from pathlib import Path

import pytest

REPORT_PATH = Path("/app/report.json")
LOG_PATH = Path("/app/access.log")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


@pytest.fixture(scope="module")
def report_text():
    return REPORT_PATH.read_text()


@pytest.fixture(scope="module")
def report(report_text):
    return json.loads(report_text)


def expected_report():
    paths = Counter()
    ips = set()
    total = 0

    with LOG_PATH.open() as log_file:
        for line in log_file:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            match = re.search(r'"[A-Z]+ (\S+) HTTP/[^ ]+"', line)
            if match:
                paths[match.group(1)] += 1

    return {
        "total_requests": total,
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0],
    }


def test_success_criterion_1_report_is_valid_json(report_text):
    """Success criterion 1: /app/report.json must be valid JSON."""
    json.loads(report_text)


def test_success_criterion_2_report_has_exact_schema(report):
    """Success criterion 2: the report must be an object with exactly the required keys."""
    assert isinstance(report, dict)
    assert set(report) == EXPECTED_KEYS


def test_success_criterion_3_total_requests(report):
    """Success criterion 3: total_requests must equal the number of non-empty log lines."""
    assert report["total_requests"] == expected_report()["total_requests"]


def test_success_criterion_4_unique_ips(report):
    """Success criterion 4: unique_ips must equal the number of distinct client IP addresses."""
    assert report["unique_ips"] == expected_report()["unique_ips"]


def test_success_criterion_5_top_path(report):
    """Success criterion 5: top_path must be the most frequent request path."""
    assert report["top_path"] == expected_report()["top_path"]
