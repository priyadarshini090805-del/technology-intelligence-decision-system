def render_dashboard(results):
    print("TRL:", results["trl"][-3:])
    print("Signals:", results["signals"][-3:])
    print("Forecast confidence:", results["forecast"]["confidence"])
    print("Strategic decisions:")
    for d in results["decisions"]:
        print("-", d)
