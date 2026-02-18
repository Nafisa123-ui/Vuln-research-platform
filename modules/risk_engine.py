def classify(severity):
    mapping = {
        "Low": "Minor Risk",
        "Medium": "Moderate Risk",
        "High": "Serious Risk",
        "Critical": "Severe Exploitable Risk"
    }
    return mapping.get(severity, "Unknown")