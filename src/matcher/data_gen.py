
import json
import random
import argparse

from datetime import datetime, timedelta, timezone
from pathlib import Path


# Fixed reference date ensures reproducible timestamps.
REFERENCE_DATE = datetime(2026, 12, 31, tzinfo=timezone.utc)

CITIES = [
    "Lahore",
    "Karachi",
    "Islamabad",
    "Rawalpindi",
    "Peshawar",
    "Faisalabad",
]

SKILLS = [
    "Python",
    "Java",
    "JavaScript",
    "Node.js",
    "NodeJS",
    "React",
    "Django",
    "Flask",
    "SQL",
    "MySQL",
    "PostgreSQL",
    "HTML",
    "CSS",
    "Git",
    "Docker",
    "Machine Learning",
    "Data Analysis",
    "FastAPI",
    "C++",
    "AWS",
]

JOB_TITLES = [
    "Python Developer",
    "Frontend Developer",
    "Backend Developer",
    "Full Stack Developer",
    "Data Analyst",
    "Machine Learning Engineer",
    "Software Engineer",
    "Django Developer",
    "AI Engineer",
    "DevOps Engineer",
]


def random_timestamp(rng, months=6):
    """Generate a deterministic timestamp within the last six months."""

    days = rng.randint(0, months * 30)

    timestamp = REFERENCE_DATE - timedelta(
        days=days,
        seconds=rng.randint(0, 86399)
    )

    return timestamp.isoformat()

def application_timestamp(rng, job):
    job_date = datetime.fromisoformat(job["created_at"])

    available_seconds = int(
        (REFERENCE_DATE - job_date).total_seconds()
    )

    applied_date = job_date + timedelta(
        seconds=rng.randint(0, available_seconds)
    )

    return applied_date.isoformat()

def generate_candidates(rng, count=300):
    """Generate synthetic candidate profiles."""

    candidates = []

    for i in range(1, count + 1):

        # Include fresh graduates and experienced candidates.
        years_exp = rng.choices(
            [0, 1, 2, 3, 4, 5, 6, 7],
            weights=[25, 20, 15, 12, 10, 8, 6, 4]
        )[0]

        # Some candidates have sparse skill profiles.
        skill_count = rng.randint(1, 3) if years_exp == 0 else rng.randint(3, 8)

        raw_skills = rng.sample(SKILLS, skill_count)

        # Introduce realistic inconsistencies.
        raw_skills = [
            rng.choice([
                skill,
                skill.lower(),
                skill.upper(),
                skill + " "
            ])
            for skill in raw_skills
        ]

        city = rng.choice(CITIES)

        resume_text = (
            f"Candidate based in {city}. "
            f"Experience: {years_exp} years. "
            f"Technical skills: {', '.join(raw_skills)}."
        )

        candidates.append({
            "candidate_id": f"C{i:03d}",
            "city": city,
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text
        })

    return candidates


def generate_jobs(rng, count=60):
    """Generate synthetic job postings."""

    jobs = []

    for i in range(1, count + 1):

        required_count = rng.randint(2, 4)

        required_skills = rng.sample(SKILLS, required_count)

        remaining_skills = [
            skill for skill in SKILLS
            if skill not in required_skills
        ]

        preferred_skills = rng.sample(
            remaining_skills,
            rng.randint(1, 3)
        )

        jobs.append({
            "job_id": f"J{i:03d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": random_timestamp(rng)
        })

    return jobs


def generate_applications(rng, candidates, jobs, count=1200):
    """Generate candidate-job application outcomes."""

    applications = []

    # Unique candidate-job combinations.
    all_pairs = [
        (candidate, job)
        for candidate in candidates
        for job in jobs
    ]

    selected_pairs = rng.sample(all_pairs, count)

    for candidate, job in selected_pairs:

        candidate_skills = {
            skill.strip().lower()
            for skill in candidate["raw_skills"]
        }

        required_skills = {
            skill.strip().lower()
            for skill in job["required_skills"]
        }

        preferred_skills = {
            skill.strip().lower()
            for skill in job["preferred_skills"]
        }

        required_matches = len(candidate_skills & required_skills)
        preferred_matches = len(candidate_skills & preferred_skills)

        # A simple synthetic outcome rule.
        # This is not a real hiring prediction model.
        score = (
            required_matches * 0.25
            + preferred_matches * 0.10
            + min(candidate["years_exp"], 5) * 0.04
            + rng.random() * 0.30
        )

        shortlisted = int(score >= 0.45)

        applications.append({
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": application_timestamp(rng, job),
            "shortlisted": shortlisted
        })

    return applications


def write_jsonl(records, file_path):
    """Save records as deterministic JSONL."""

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", encoding="utf-8", newline="\n") as file:

        for record in records:
            line = json.dumps(
                record,
                sort_keys=True,
                ensure_ascii=False
            )

            file.write(line + "\n")


def generate_dataset(seed=42, output_dir=None):
    """Generate and optionally save all three datasets."""

    rng = random.Random(seed)

    candidates = generate_candidates(rng)
    jobs = generate_jobs(rng)

    applications = generate_applications(
        rng,
        candidates,
        jobs
    )

    if output_dir is not None:

        output_dir = Path(output_dir)

        write_jsonl(
            candidates,
            output_dir / "candidates.jsonl"
        )

        write_jsonl(
            jobs,
            output_dir / "jobs.jsonl"
        )

        write_jsonl(
            applications,
            output_dir / "applications.jsonl"
        )

    return candidates, jobs, applications


def main():

    parser = argparse.ArgumentParser(
        description="Generate synthetic resume matching datasets."
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=42
    )

    parser.add_argument(
        "--output-dir",
        default="data/synthetic"
    )

    args = parser.parse_args()

    candidates, jobs, applications = generate_dataset(
        seed=args.seed,
        output_dir=args.output_dir
    )

    print("Synthetic datasets generated successfully!")
    print(f"Candidates: {len(candidates)}")
    print(f"Jobs: {len(jobs)}")
    print(f"Applications: {len(applications)}")
    print(f"Output directory: {args.output_dir}")


if __name__ == "__main__":
    main()
