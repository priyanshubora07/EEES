import matplotlib.pyplot as plt

def calculate_trophic_levels(initial_energy):
    levels = ["Producers", "Primary Consumers", "Secondary Consumers", "Tertiary Consumers"]
    available = []
    lost = []

    current = initial_energy
    for i in range(len(levels)):
        available.append(current)
        if i < len(levels) - 1:
            energy_lost = current * 0.90
            lost.append(energy_lost)
            current = current * 0.10
        else:
            lost.append(0.0)  # Top trophic level in this chain

    return levels, available, lost

def display_table(ecosystem_name, levels, available, lost):
    print(f"\n--- Energy Flow Table: {ecosystem_name} Ecosystem ---")
    print(f"{'Trophic Level':<22}{'Available Energy (J)':<24}{'Energy Lost (90%) (J)'}")
    print("-" * 68)
    for lvl, avail, l in zip(levels, available, lost):
        lost_str = f"{l:.2f}" if l > 0 else "N/A (Top Level)"
        print(f"{lvl:<22}{avail:<24.2f}{lost_str}")

def main():
    print("--- Ecosystem Energy Flow Simulator (10% Rule) ---")
    forest_energy = float(input("Enter initial producer energy for Forest Ecosystem (in Joules): "))
    grassland_energy = float(input("Enter initial producer energy for Grassland Ecosystem (in Joules): "))

    levels, forest_avail, forest_lost = calculate_trophic_levels(forest_energy)
    _, grass_avail, grass_lost = calculate_trophic_levels(grassland_energy)

    display_table("Forest", levels, forest_avail, forest_lost)
    display_table("Grassland", levels, grass_avail, grass_lost)

    # Graphical Comparison
    x = range(len(levels))
    width = 0.35

    plt.figure(figsize=(9, 5))
    plt.bar([i - width/2 for i in x], forest_avail, width=width, label="Forest Ecosystem", color="forestgreen")
    plt.bar([i + width/2 for i in x], grass_avail, width=width, label="Grassland Ecosystem", color="goldenrod")

    plt.yscale("log")  # Log scale makes the 10% drop across levels clearly visible
    plt.xticks(x, levels)
    plt.ylabel("Available Energy (Joules - Log Scale)")
    plt.title("Energy Flow Comparison: Forest vs. Grassland Ecosystem")
    plt.legend()
    plt.grid(axis='y', linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
