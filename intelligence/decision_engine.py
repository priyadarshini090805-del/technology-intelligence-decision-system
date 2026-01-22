def generate_decision_signals(trl_series, forecast_confidence, signals):
    """
    Converts intelligence outputs into strategic decisions.
    """

    latest_trl = trl_series[-1]["trl"]
    velocity = trl_series[-1]["velocity"]
    acceleration = trl_series[-1]["acceleration"]
    regime_change = trl_series[-1]["regime_change"]
    signal_strength = signals[-1]["signal_score"]

    decisions = []

    # 1. Investment decision
    if latest_trl < 4 and signal_strength >= 0.6:
        decisions.append("Increase R&D investment (early-stage opportunity)")

    elif 4 <= latest_trl < 7 and velocity > 0.3:
        decisions.append("Accelerate development and prototyping")

    elif latest_trl >= 7 and forecast_confidence >= 0.6:
        decisions.append("Prepare for deployment and scaling")

    # 2. Risk / caution signals
    if regime_change and acceleration < 0:
        decisions.append("Monitor closely: possible technology saturation or transition")

    if forecast_confidence < 0.5:
        decisions.append("High uncertainty: avoid irreversible commitments")

    # 3. Strategic posture
    if latest_trl >= 8 and signal_strength >= 0.7:
        decisions.append("Strategic technology: maintain competitive advantage")

    if not decisions:
        decisions.append("No immediate strategic action required")

    return decisions
