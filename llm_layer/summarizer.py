def generate_tech_summary(structured_data):
    trl_now = structured_data["trl"][-1]["trl"]
    signal_now = structured_data["signals"][-1]["signal_score"]
    confidence = structured_data["forecast_confidence"]

    return (
        f"Current TRL is {trl_now}. "
        f"Signal strength is {signal_now}. "
        f"Forecast confidence is {confidence}. "
        f"Technology shows structured and explainable maturity progression."
    )
