
import sys
from pathlib import Path

# Make the src directory available for imports.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from matcher.data_gen import generate_dataset


def test_same_seed_produces_identical_files(tmp_path):

    output_one = tmp_path / "first"
    output_two = tmp_path / "second"

    generate_dataset(seed=42, output_dir=output_one)
    generate_dataset(seed=42, output_dir=output_two)

    filenames = [
        "candidates.jsonl",
        "jobs.jsonl",
        "applications.jsonl"
    ]

    for filename in filenames:

        first_file = (output_one / filename).read_bytes()
        second_file = (output_two / filename).read_bytes()

        assert first_file == second_file


def test_dataset_record_counts():

    candidates, jobs, applications = generate_dataset(seed=42)

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200


def test_application_records_are_valid():

    candidates, jobs, applications = generate_dataset(seed=42)

    candidate_ids = {
        candidate["candidate_id"] for candidate in candidates
    }

    job_ids = {
        job["job_id"] for job in jobs
    }

    for application in applications:

        assert application["candidate_id"] in candidate_ids
        assert application["job_id"] in job_ids
        assert application["shortlisted"] in (0, 1)
