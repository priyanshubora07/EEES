import matplotlib.pyplot as plt

def classify_aqi(aqi):
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    else:
        return "Severe"

def main():
    print("--- Environmental Pollution Monitoring System ---")
    aqi = float(input("Enter Air Quality Index (AQI): "))
    ph = float(input("Enter Water pH (0 - 14): "))
    turbidity = float(input("Enter Water Turbidity (NTU): "))
    do = float(input("Enter Dissolved Oxygen (mg/L): "))
    noise = float(input("Enter Noise Level (dB): "))
    noise_limit = float(input("Enter Permissible Noise Limit (dB, e.g., 55): "))

    # Analysis
    aqi_category = classify_aqi(aqi)
    ph_status = "Normal (6.5 - 8.5)" if 6.5 <= ph <= 8.5 else "Abnormal (Polluted)"
    noise_status = "Within Limit" if noise <= noise_limit else f"Exceeds Limit by {noise - noise_limit:.1f} dB"

    # Normalize pollution severity (0 to 100+ scale) to identify the most polluted parameter
    air_severity = (aqi / 100.0) * 100  # 100 AQI as baseline threshold
    water_severity = 0
    if not (6.5 <= ph <= 8.5):
        water_severity += abs(ph - 7.5) * 20
    if turbidity > 5:  # Standard safe limit ~5 NTU
        water_severity += (turbidity / 5.0) * 50
    if do < 5:  # Healthy DO is >= 5 mg/L
        water_severity += ((5 - do) / 5.0) * 100
    noise_severity = (noise / noise_limit) * 100 if noise_limit > 0 else 0

    severities = {
        "Air Pollution": air_severity,
        "Water Pollution": water_severity,
        "Noise Pollution": noise_severity
    }
    most_polluted = max(severities, key=severities.get)

    print("\n--- Environmental Pollution Analysis Report ---")
    print(f"Air Quality (AQI: {aqi})          : {aqi_category}")
    print(f"Water Quality (pH: {ph})          : {ph_status}")
    print(f"Water Turbidity / DO              : {turbidity} NTU / {do} mg/L")
    print(f"Noise Level ({noise} dB)          : {noise_status}")
    print(f"Most Polluted Parameter           : {most_polluted}")

    print("\n--- Suggested Prevention & Control Measures ---")
    if aqi > 100:
        print("- Air: Promote public transport, enforce industrial emission filters, and increase urban greenery.")
    if not (6.5 <= ph <= 8.5) or turbidity > 5 or do < 5:
        print("- Water: Treat sewage/industrial effluents before discharge and prevent agricultural runoff.")
    if noise > noise_limit:
        print("- Noise: Enforce silent zones, use acoustic barriers, and restrict loudspeakers/honking.")
    if aqi <= 100 and (6.5 <= ph <= 8.5) and turbidity <= 5 and do >= 5 and noise <= noise_limit:
        print("- All parameters are within safe limits. Continue routine monitoring and sustainable practices.")

    # Graphical Comparison
    plt.figure(figsize=(8, 5))
    colors = ['#ff6b6b', '#4ecdc4', '#ffd93d']
    plt.bar(severities.keys(), severities.values(), color=colors)
    plt.axhline(100, color='red', linestyle='--', label='Safe Threshold Baseline (100)')
    plt.ylabel("Pollution Severity Index")
    plt.title("Comparison of Environmental Pollution Levels")
    plt.legend()
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
