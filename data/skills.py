import csv
from pathlib import Path


DATASET_FILE = Path(__file__).with_name("skills_dataset.csv")


def load_skill_dataset():
    skills_data = []

    with open(DATASET_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            skill_name = row.get("skill", "").strip().lower()
            category = row.get("category", "").strip()
            aliases_text = row.get("aliases", "").strip().lower()

            aliases = []

            if aliases_text:
                aliases = [
                    alias.strip()
                    for alias in aliases_text.split("|")
                    if alias.strip()
                ]

            if skill_name:
                skills_data.append({
                    "skill": skill_name,
                    "category": category,
                    "aliases": aliases
                })

    return skills_data


def get_skill_terms():
    skills_data = load_skill_dataset()
    skill_terms = {}

    for item in skills_data:
        main_skill = item["skill"]
        aliases = item["aliases"]

        skill_terms[main_skill] = [main_skill] + aliases

    return skill_terms


def get_all_skills():
    skills_data = load_skill_dataset()

    skills = []

    for item in skills_data:
        skills.append(item["skill"])

    return sorted(list(set(skills)))