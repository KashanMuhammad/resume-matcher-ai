
import json
import re
from pathlib import Path


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]
TAXONOMY_FILE = PROJECT_ROOT / "data" / "taxonomy.json"


def load_taxonomy():
    """Load canonical skills and aliases from taxonomy.json."""

    if not TAXONOMY_FILE.exists():
        raise FileNotFoundError(
            f"Taxonomy file not found: {TAXONOMY_FILE}"
        )

    with TAXONOMY_FILE.open("r", encoding="utf-8") as file:
        taxonomy = json.load(file)

    if not isinstance(taxonomy, dict):
        raise ValueError("Taxonomy must be a JSON object.")

    return taxonomy


def extract_skills(text: str) -> dict:
    """
    Extract and normalize skills from resume or job text.

    Returns:
        {
            "canonical_skills": [...],
            "matched_aliases": [...]
        }
    """

    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    if not text.strip():
        return {
            "canonical_skills": [],
            "matched_aliases": []
        }

    taxonomy = load_taxonomy()

    canonical_skills = set()
    matched_aliases = set()

    for canonical, aliases in taxonomy.items():

        for alias in aliases:

            # Escape special regex characters
            escaped_alias = re.escape(alias)

            # Prevent partial-word matches
            pattern = (
                r"(?<![A-Za-z0-9_+#.])"
                + escaped_alias
                + r"(?![A-Za-z0-9_+#])"
            )

            matches = re.finditer(
                pattern,
                text,
                flags=re.IGNORECASE
            )

            for match in matches:
                canonical_skills.add(canonical)
                matched_aliases.add(match.group(0))

    return {
        "canonical_skills": sorted(canonical_skills),
        "matched_aliases": sorted(
            matched_aliases,
            key=str.casefold
        )
    }
