import matplotlib.pyplot as plt

def main():
    sources = ["Coal", "Petroleum", "Solar", "Wind", "Biomass"]
    renewable_sources = {"Solar", "Wind", "Biomass"}
    energy_data = {}

    print("--- Enter Energy Generated (in kWh) ---")
    for source in sources:
        while True:
            try:
                val = float(input(f"{source}: "))
                if val < 0:
                    print("Please enter a non-negative value.")
                    continue
                energy_data[source] = val
                break
            except ValueError:
                print("Invalid input. Please enter a number.")

    total_energy = sum(energy_data.values())
    if total_energy == 0:
        print("\nTotal energy is 0 kWh. Cannot compute percentages.")
        return

    renewable_total = sum(v for k, v in energy_data.items() if k in renewable_sources)
    non_renewable_total = total_energy - renewable_total
    max_source = max(energy_data, key=energy_data.get)

    print("\n--- Energy Consumption Summary ---")
    print(f"{'Source':<15}{'Category':<18}{'Energy (kWh)':<15}{'Contribution (%)'}")
    print("-" * 65)
    for source, val in energy_data.items():
        category = "Renewable" if source in renewable_sources else "Non-Renewable"
        pct = (val / total_energy) * 100
        print(f"{source:<15}{category:<18}{val:<15.2f}{pct:.2f}%")

    print("-" * 65)
    print(f"Total Energy Generated      : {total_energy:.2f} kWh")
    print(f"Total Renewable Energy      : {renewable_total:.2f} kWh ({(renewable_total/total_energy)*100:.2f}%)")
    print(f"Total Non-Renewable Energy  : {non_renewable_total:.2f} kWh ({(non_renewable_total/total_energy)*100:.2f}%)")
    print(f"Maximum Contributing Source : {max_source} ({energy_data[max_source]:.2f} kWh)")

    # Graphical Comparison (Bar Chart + Pie Chart)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    colors = ['#555555', '#8B4513', '#FFD700', '#1E90FF', '#228B22']

    # Bar Graph
    ax1.bar(energy_data.keys(), energy_data.values(), color=colors)
    ax1.set_title("Energy Generation by Source (kWh)")
    ax1.set_xlabel("Energy Source")
    ax1.set_ylabel("Energy (kWh)")

    # Pie Chart
    ax2.pie(energy_data.values(), labels=energy_data.keys(), autopct='%1.1f%%', colors=colors, startangle=140)
    ax2.set_title("Percentage Contribution of Energy Sources")

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
