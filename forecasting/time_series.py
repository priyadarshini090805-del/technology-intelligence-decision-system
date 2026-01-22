def forecast_maturity(series, horizon: int):
    forecast = []

    if len(series) < 2:
        last_trl = series[-1]["trl"]
        slope = 0.1
    else:
        last_trl = series[-1]["trl"]
        slope = series[-1]["trl"] - series[-2]["trl"]

    for i in range(1, horizon + 1):
        projected = min(last_trl + slope * i, 9)
        forecast.append({
            "year_ahead": i,
            "trl": round(projected, 2)
        })

    trend_confidence = min(1.0, abs(slope) * 5)

    recent_trls = [x["trl"] for x in series[-3:]]
    variance = max(recent_trls) - min(recent_trls)
    stability_confidence = 1.0 - min(1.0, variance)

    confidence = round(
        0.6 * trend_confidence + 0.4 * stability_confidence,
        2
    )

    return {
        "forecast": forecast,
        "confidence": confidence
    }
