def calculate_cvss(av, ac, pr, ui, impact):
    # Simple weighted calculation (educational model)
    score = (
        float(av) * 0.25 +
        float(ac) * 0.2 +
        float(pr) * 0.15 +
        float(ui) * 0.1 +
        float(impact) * 0.3
    ) * 10

    return round(score, 1)


def severity_from_score(score):
    if score >= 9:
        return "Critical"
    elif score >= 7:
        return "High"
    elif score >= 4:
        return "Medium"
    else:
        return "Low"

