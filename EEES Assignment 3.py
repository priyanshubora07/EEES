def main():
    species_db = []

    print("--- Biodiversity Monitoring System ---")
    n = int(input("Enter the number of species to record: "))

    for i in range(n):
        print(f"\nSpecies {i + 1}:")
        name = input("  Name (Plant/Animal): ").strip()
        sp_type = input("  Type (Plant/Animal): ").strip().capitalize()
        count = int(input("  Number of individuals: "))
        category = input("  Category (Common / Endangered / Endemic): ").strip().capitalize()

        species_db.append({
            "name": name,
            "type": sp_type,
            "count": count,
            "category": category
        })

    if not species_db:
        print("No species data recorded.")
        return

    total_species = len(species_db)
    total_population = sum(s["count"] for s in species_db)
    lowest_species = min(species_db, key=lambda x: x["count"])
    endangered_count = sum(1 for s in species_db if s["category"] == "Endangered")
    endangered_pct = (endangered_count / total_species) * 100

    print("\n--- Biodiversity Database ---")
    print(f"{'Species Name':<20}{'Type':<12}{'Population':<14}{'Category'}")
    print("-" * 60)
    for s in species_db:
        print(f"{s['name']:<20}{s['type']:<12}{s['count']:<14}{s['category']}")

    print("\n--- Population Analysis ---")
    print(f"Total Number of Species       : {total_species}")
    print(f"Total Population              : {total_population}")
    print(f"Species with Lowest Population: {lowest_species['name']} ({lowest_species['count']} individuals)")
    print(f"Endangered Species Percentage : {endangered_pct:.2f}%")

    print("\n--- Suggested Conservation Measures ---")
    if endangered_pct >= 50:
        print("- CRITICAL: Establish strict protected areas / wildlife sanctuaries immediately.")
        print("- Implement captive breeding and seed bank programs for endangered species.")
    elif endangered_pct > 0:
        print("- Monitor endangered species closely and restrict habitat encroachment.")
        print("- Launch local community awareness and anti-poaching initiatives.")
    else:
        print("- Ecosystem currently shows no endangered species; maintain regular monitoring.")

    if any(s["category"] == "Endemic" for s in species_db):
        print("- Protect native micro-habitats to prevent invasive species from threatening endemic life.")
    if lowest_species["count"] < 50:
        print(f"- Prioritize immediate conservation action for '{lowest_species['name']}' due to critically low numbers.")

if __name__ == "__main__":
    main()
