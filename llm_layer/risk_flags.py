def generate_risk_flags(structured_data):
    trl = structured_data["trl"][-1]["trl"]
    confidence = structured_data["forecast_confidence"]

    risks = []

    if trl < 4:
        risks.append("Low technology maturity")

    if confidence < 0.6:
        risks.append("Low forecast confidence")

    if not risks:
        risks.append("No major risks detected")

    return risks
