
import random
import json
from pathlib import Path
from datetime import datetime, timedelta, timezone

# Fixed seed for reproducible data
SEED = 42

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data" / "synthetic"

# Create output directory if it doesn't exist
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Random generator
rng = random.Random(SEED)

print("Resume Matcher AI - Data Generator")
print("Random seed:", SEED)
print("Output directory:", DATA_DIR)


# Available candidate information

CITIES = [
    "Islamabad",
    "Lahore",
    "Karachi",
    "Peshawar",
    "Kohat",
    "Rawalpindi",
    "Faisalabad",
    "Multan",
    "Quetta"
]

SKILLS = [
    "Python",
    "python ",
    "Java",
    "JavaScript",
    "Node.js",
    "NodeJS",
    "Flutter",
    "Dart",
    "Firebase",
    "React",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "FastAPI",
    "Docker",
    "AWS",
    "C++",
    "Data Analysis"
]


def generate_candidates(count=300):
    candidates = []

    for i in range(1, count + 1):

        # Generate experience between 0 and 10 years
        years_exp = rng.choices(
            population=list(range(0, 11)),
            weights=[30, 20, 15, 10, 8, 6, 4, 3, 2, 1, 1]
        )[0]

        # Generate between 1 and 6 skills
        raw_skills = rng.sample(
            SKILLS,
            k=rng.randint(1, 6)
        )

        # Generate resume text
        resume_text = (
            f"Software professional with {years_exp} years "
            f"of experience. Skills include "
            f"{', '.join(raw_skills)}."
        )

        candidate = {
            "candidate_id": f"C{i:03d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text
        }

        candidates.append(candidate)

    return candidates


# Generate candidates
candidates = generate_candidates()

print("Total candidates generated:", len(candidates))



# Available job titles and their required skills

JOB_TEMPLATES = [
    {
        "title": "Python Developer",
        "required": ["Python", "FastAPI", "SQL"],
        "preferred": ["Docker", "AWS"]
    },
    {
        "title": "Flutter Developer",
        "required": ["Flutter", "Dart", "Firebase"],
        "preferred": ["REST APIs", "Git"]
    },
    {
        "title": "AI Engineer",
        "required": ["Python", "Machine Learning"],
        "preferred": ["Deep Learning", "Docker"]
    },
    {
        "title": "Data Scientist",
        "required": ["Python", "SQL", "Data Analysis"],
        "preferred": ["Machine Learning", "Deep Learning"]
    },
    {
        "title": "Backend Developer",
        "required": ["Python", "SQL", "FastAPI"],
        "preferred": ["Docker", "AWS"]
    },
    {
        "title": "Frontend Developer",
        "required": ["JavaScript", "React"],
        "preferred": ["Node.js", "SQL"]
    },
    {
        "title": "Machine Learning Engineer",
        "required": ["Python", "Machine Learning"],
        "preferred": ["Deep Learning", "AWS"]
    }
]


def generate_jobs(count=60):
    jobs = []

    start_date = datetime(
        2026, 6, 1, tzinfo=timezone.utc
    )

    for i in range(1, count + 1):

        template = rng.choice(JOB_TEMPLATES)

        created_at = start_date + timedelta(
            days=rng.randint(0, 179),
            hours=rng.randint(0, 23)
        )

        job = {
            "job_id": f"J{i:03d}",
            "title": template["title"],
            "required_skills": template["required"],
            "preferred_skills": template["preferred"],
            "created_at": created_at.isoformat()
        }

        jobs.append(job)

    return jobs


# Generate jobs
jobs = generate_jobs()

print("Total jobs generated:", len(jobs))



def generate_applications(
    candidates,
    jobs,
    count=1200
):
    applications = []

    # Generate timestamps across six months
    start_date = datetime(
        2026, 6, 1, tzinfo=timezone.utc
    )

    for _ in range(count):

        candidate = rng.choice(candidates)
        job = rng.choice(jobs)

        # Compare candidate skills with job requirements
        candidate_skills = {
            skill.strip().lower()
            for skill in candidate["raw_skills"]
        }

        required_skills = {
            skill.strip().lower()
            for skill in job["required_skills"]
        }

        matching_skills = (
            candidate_skills & required_skills
        )

        match_ratio = (
            len(matching_skills) / len(required_skills)
        )

        # Calculate a simple synthetic shortlist probability
        probability = (
            0.10
            + match_ratio * 0.65
            + min(candidate["years_exp"], 5) * 0.03
        )

        probability = min(probability, 0.95)

        shortlisted = int(
            rng.random() < probability
        )

        applied_at = start_date + timedelta(
            days=rng.randint(0, 179),
            hours=rng.randint(0, 23),
            minutes=rng.randint(0, 59)
        )

        application = {
            "candidate_id": candidate["candidate_id"],
            "job_id": job["job_id"],
            "applied_at": applied_at.isoformat(),
            "shortlisted": shortlisted
        }

        applications.append(application)

    return applications


# Generate application outcomes
applications = generate_applications(
    candidates,
    jobs
)

print("Total applications generated:", len(applications))
print(
    "Shortlisted:",
    sum(app["shortlisted"] for app in applications)
)
print(
    "Not shortlisted:",
    sum(1 for app in applications if app["shortlisted"] == 0)
)



def save_jsonl(data, filename):
    """Save records as JSONL with deterministic formatting."""

    output_path = DATA_DIR / filename

    with output_path.open("w", encoding="utf-8", newline="\n") as file:
        for record in data:
            line = json.dumps(
                record,
                ensure_ascii=False,
                sort_keys=True
            )
            file.write(line + "\n")

    print(f"Saved {len(data)} records to {output_path}")


# Save all three datasets
save_jsonl(candidates, "candidates.jsonl")
save_jsonl(jobs, "jobs.jsonl")
save_jsonl(applications, "applications.jsonl")

print("\nAll synthetic datasets saved successfully!")
