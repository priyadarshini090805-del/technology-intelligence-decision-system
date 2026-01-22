def compute_signal_strength(features):
    signals = []

    for row in features:
        score = 0.0
        if row["patents"] > 2:
            score += 0.4
        if row["citations"] > 5:
            score += 0.4
        if row["assignees"] > 2:
            score += 0.2

        signals.append({
            "year": row["year"],
            "signal_score": round(score, 2)
        })

    return signals
