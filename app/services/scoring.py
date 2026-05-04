from app.core.profile import PROFILE


SCORING_RULES = {
    "must_have": 25,
    "nice_to_have": 10,
    "avoid": -40,
    "role_match": 30,
    "location_match": 10,
}


def calculate_score(description: str, title: str = "", location: str = "") -> int:
    if not description:
        return 0

    description = description.lower()
    title = (title or "").lower()
    location = (location or "").lower()

    score = 0

    # 🧠 ROLE MATCH (muy importante)
    for role in PROFILE["target_roles"]:
        if role in title:
            score += SCORING_RULES["role_match"]

    # 🧠 MUST HAVE
    for keyword in PROFILE["must_have"]:
        if keyword in description:
            score += SCORING_RULES["must_have"]

    # 🧠 NICE TO HAVE
    for keyword in PROFILE["nice_to_have"]:
        if keyword in description:
            score += SCORING_RULES["nice_to_have"]

    # 🧠 AVOID
    for keyword in PROFILE["avoid"]:
        if keyword in description:
            score += SCORING_RULES["avoid"]

    # 📍 LOCATION MATCH
    for loc in PROFILE["locations"]:
        if loc in location:
            score += SCORING_RULES["location_match"]

    return score

def classify_score(score: int) -> str:
    if score >= 60:
        return "high"
    elif score >= 20:
        return "medium"
    else:
        return "low"