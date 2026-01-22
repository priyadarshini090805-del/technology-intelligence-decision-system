import math

def fit_s_curve(features):
    curve = []
    K = sum(row["patents"] for row in features)
    r = 0.35
    t0 = len(features) // 2

    for i, row in enumerate(features):
        maturity = K / (1 + math.exp(-r * (i - t0)))
        curve.append({
            "year": row["year"],
            "maturity": round(maturity, 2)
        })

    return curve
