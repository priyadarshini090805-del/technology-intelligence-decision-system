def compute_trl(yearly_features):
    trl_series = []
    current_trl = 1.0
    prev_velocity = 0.0

    for row in yearly_features:
        signal_strength = row["patents"] + row["assignees"]

        delta = 0.05 * signal_strength
        current_trl = min(current_trl + delta, 9)

        velocity = delta
        acceleration = velocity - prev_velocity
        prev_velocity = velocity

        regime_change = acceleration < 0

        trl_series.append({
            "year": row["year"],
            "trl": round(current_trl, 2),
            "velocity": round(velocity, 3),
            "acceleration": round(acceleration, 3),
            "regime_change": regime_change
        })

    return trl_series
