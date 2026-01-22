from ingestion.patents import fetch_patents
from preprocessing.feature_engineering import compute_yearly_features
from intelligence.trl_inference import compute_trl
from intelligence.s_curve import fit_s_curve
from intelligence.weak_signals import compute_signal_strength
from intelligence.convergence import detect_convergence
from intelligence.decision_engine import generate_decision_signals
from forecasting.time_series import forecast_maturity
from llm_layer.summarizer import generate_tech_summary
from llm_layer.risk_flags import generate_risk_flags
from storage.database import save_results
from visualization.dashboards import render_dashboard


def run_full_pipeline(technology: str):
    patents = fetch_patents(technology, 2000, 2025)
    features = compute_yearly_features(patents)

    trl = compute_trl(features)
    s_curve = fit_s_curve(features)
    signals = compute_signal_strength(features)
    convergence = detect_convergence([], [])

    forecast_result = forecast_maturity(trl, 10)

    summary = generate_tech_summary({
        "trl": trl,
        "signals": signals,
        "forecast_confidence": forecast_result["confidence"]
    })

    risks = generate_risk_flags({
        "trl": trl,
        "forecast_confidence": forecast_result["confidence"]
    })

    decisions = generate_decision_signals(
        trl_series=trl,
        forecast_confidence=forecast_result["confidence"],
        signals=signals
    )

    results = {
        "trl": trl,
        "s_curve": s_curve,
        "signals": signals,
        "convergence": convergence,
        "forecast": forecast_result,
        "summary": summary,
        "risks": risks,
        "decisions": decisions
    }

    save_results(results)
    render_dashboard(results)
