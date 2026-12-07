
import json
import subprocess
import sys
from pathlib import Path


# Project directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

GENERATOR = PROJECT_ROOT / "src" / "matcher" / "data_gen.py"

DATA_DIR = PROJECT_ROOT / "data" / "synthetic"


def run_generator():
    """Run the data generator as a fresh Python process."""

    subprocess.run(
        [sys.executable, str(GENERATOR)],
        cwd=PROJECT_ROOT,
        check=True,
        capture_output=True,
        text=True
    )


def read_jsonl(filename):
    """Read JSONL records from a file."""

    file_path = DATA_DIR / filename

    with file_path.open("r", encoding="utf-8") as file:
        return [
            json.loads(line)
            for line in file
            if line.strip()
        ]


def test_dataset_counts():
    """Check that all datasets have the correct number of records."""

    run_generator()

    candidates = read_jsonl("candidates.jsonl")
    jobs = read_jsonl("jobs.jsonl")
    applications = read_jsonl("applications.jsonl")

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200


def test_reproducibility():
    """Check that two generator runs produce identical files."""

    run_generator()

    first_run = {
        filename: (DATA_DIR / filename).read_bytes()
        for filename in [
            "candidates.jsonl",
            "jobs.jsonl",
            "applications.jsonl"
        ]
    }

    run_generator()

    second_run = {
        filename: (DATA_DIR / filename).read_bytes()
        for filename in [
            "candidates.jsonl",
            "jobs.jsonl",
            "applications.jsonl"
        ]
    }

    assert first_run == second_run


def test_application_values():
    """Check application records and shortlist values."""

    run_generator()

    applications = read_jsonl("applications.jsonl")

    for application in applications:
        assert application["shortlisted"] in [0, 1]

        assert application["candidate_id"].startswith("C")
        assert application["job_id"].startswith("J")
