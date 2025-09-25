import json

def scrape_suppliers():
    # Example mock data (instead of hitting real sites)
    suppliers = [
        {"id": 1, "name": "GreenSteel Scrap Co.", "location": "Chennai", "price_per_ton": 25000},
        {"id": 2, "name": "IronCycle Traders", "location": "Mumbai", "price_per_ton": 27000},
        {"id": 3, "name": "EcoScrap Metals", "location": "Delhi", "price_per_ton": 26000}
    ]

    with open("suppliers.json", "w") as f:
        json.dump(suppliers, f, indent=4)
    print("✅ suppliers.json updated!")

if __name__ == "__main__":
    scrape_suppliers()
