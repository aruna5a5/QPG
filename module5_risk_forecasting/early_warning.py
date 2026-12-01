
def risk_classification(score):

    if score >= 76:
        return "CRITICAL"

    elif score >= 51:
        return "HIGH"

    elif score >= 26:
        return "MODERATE"

    return "LOW"


score = 82

print(risk_classification(score))
