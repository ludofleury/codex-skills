#!/usr/bin/env python3

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path


LEVEL_POINT_RANGES = {
    "Rookie": range(12, 16),
    "Trained": range(16, 19),
    "Experienced": range(19, 22),
    "Seasoned": range(22, 25),
    "Veteran": range(25, 28),
}

LEVEL_SKILL_COUNTS = {
    "Rookie": {6: 1, 7: 2, 8: 2},
    "Trained": {5: 1, 6: 2, 7: 2, 8: 2},
    "Experienced": {4: 1, 5: 1, 6: 1, 7: 2, 8: 2},
    "Seasoned": {3: 1, 4: 1, 5: 1, 6: 2, 7: 2, 8: 2},
    "Veteran": {2: 1, 3: 1, 4: 1, 5: 2, 6: 2, 7: 2, 8: 2},
}

REQUIRED_MARKERS = [
    "**Background**",
    "**Quote**",
    "**Items**",
    "**Cool**",
    "**Uncool**",
    "**Residence**",
    "**Caractéristiques**",
    "**Compétences**",
    "**Photo**",
]


def fail(message: str) -> None:
    print(f"ERROR: {message}")


def extract_section(text: str, start_marker: str, end_marker: str | None) -> str:
    start = text.find(start_marker)
    if start == -1:
        return ""
    start += len(start_marker)
    if end_marker is None:
        return text[start:]
    end = text.find(end_marker, start)
    if end == -1:
        return text[start:]
    return text[start:end]


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: validate_npc_markdown.py <npc-markdown-file>")
        return 2

    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8")

    errors: list[str] = []

    for marker in REQUIRED_MARKERS:
        if marker not in text:
            errors.append(f"Missing required section marker: {marker}")

    level_match = re.search(r"\*\*Level:\s*([A-Za-z]+)\*\*", text)
    if not level_match:
        errors.append("Missing or malformed level line")
        level = None
    else:
        level = level_match.group(1)
        if level not in LEVEL_POINT_RANGES:
            errors.append(f"Unknown level: {level}")

    total_match = re.search(r"\*Total Points:\s*(\d+)\*", text)
    if not total_match:
        errors.append("Missing total points line")
        total_points = None
    else:
        total_points = int(total_match.group(1))

    age_match = re.search(r"- Age:\s*(\d+)", text)
    born_match = re.search(r"- Born:\s*(\d{4})", text)
    if age_match and born_match:
        age = int(age_match.group(1))
        born = int(born_match.group(1))
        if age not in {2033 - born, 2032 - born}:
            errors.append(
                f"Age/Born mismatch: age {age} is not consistent with birth year {born} in 2033"
            )

    characteristics_text = extract_section(text, "**Caractéristiques**", "*Total Points:")
    characteristic_values = [
        int(value)
        for value in re.findall(r"- \*\*[^*]+:\*\*\s*(\d+)", characteristics_text)
    ]
    if len(characteristic_values) != 7:
        errors.append(
            f"Expected 7 characteristic values, found {len(characteristic_values)}"
        )
    else:
        if any(value < 1 or value > 5 for value in characteristic_values):
            errors.append("Characteristic values must all be between 1 and 5")
        characteristic_sum = sum(characteristic_values)
        if total_points is not None and characteristic_sum != total_points:
            errors.append(
                f"Characteristic sum mismatch: expected {total_points}, got {characteristic_sum}"
            )
        if level and total_points not in LEVEL_POINT_RANGES[level]:
            errors.append(
                f"Total points {total_points} is outside allowed range for level {level}"
            )

    skills_text = extract_section(text, "**Compétences**", "**Affiliation**")
    skill_values = [int(value) for value in re.findall(r"- \*\*[^*]+:\*\*\s*(\d+)", skills_text)]
    if skill_values:
        if any(value < 2 or value > 9 for value in skill_values):
            errors.append("Skill values must all be between 2 and 9")
    elif "**Compétences**" in text:
        errors.append("No skill lines found in Compétences section")

    if level in LEVEL_SKILL_COUNTS:
        expected = LEVEL_SKILL_COUNTS[level]
        actual = Counter(skill_values)
        for score, expected_count in expected.items():
            actual_count = actual.get(score, 0)
            if actual_count != expected_count:
                errors.append(
                    f"Skill distribution mismatch at score {score}: expected {expected_count}, got {actual_count}"
                )
        unexpected_scores = sorted(score for score in actual if score not in expected)
        if unexpected_scores:
            errors.append(
                f"Unexpected skill scores for level {level}: {', '.join(map(str, unexpected_scores))}"
            )

    if errors:
        for error in errors:
            fail(error)
        return 1

    print("NPC markdown validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

