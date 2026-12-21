def main():
    print("--- Rainwater Harvesting & Water Conservation Calculator ---")
    area = float(input("Enter Rooftop Area (in m^2): "))
    rainfall = float(input("Enter Annual Rainfall (in mm): "))
    efficiency = float(input("Enter Collection Efficiency (decimal, e.g., 0.8 for 80%): "))
    people = int(input("Enter Number of People: "))
    daily_consumption_liters = float(input("Enter Daily Water Consumption per Person (in Liters): "))

    # Formula: V = (A * R * C) / 1000 (Result in cubic meters, m^3)
    harvested_m3 = (area * rainfall * efficiency) / 1000.0
    harvested_liters = harvested_m3 * 1000.0

    # Annual water demand
    annual_demand_liters = people * daily_consumption_liters * 365
    annual_demand_m3 = annual_demand_liters / 1000.0

    fulfillment_pct = (harvested_m3 / annual_demand_m3) * 100 if annual_demand_m3 > 0 else 0

    print("\n--- Rainwater Harvesting & Water-Saving Analysis ---")
    print(f"Potential Rainwater Harvested : {harvested_m3:.2f} m^3 ({harvested_liters:,.0f} Liters/year)")
    print(f"Annual Water Demand           : {annual_demand_m3:.2f} m^3 ({annual_demand_liters:,.0f} Liters/year)")
    print(f"Demand Fulfilled by Rainwater : {fulfillment_pct:.2f}%")

    print("\n--- Suggested Water Conservation Measures ---")
    if fulfillment_pct >= 50:
        print("- High potential! Install a large underground storage tank or recharge pit to maximize savings.")
    elif fulfillment_pct >= 20:
        print("- Moderate potential. Use harvested rainwater for gardening, flushing, and cooling systems.")
    else:
        print("- Low fulfillment percentage. Combine rainwater harvesting with greywater recycling.")

    print("- Install low-flow faucets, dual-flush toilets, and fix leaking pipes promptly.")
    print("- Conduct regular maintenance of rooftop gutters and first-flush diverters to keep water clean.")

if __name__ == "__main__":
    main()
