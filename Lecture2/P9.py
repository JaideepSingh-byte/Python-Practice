warehouse = [
    {"item": "AA Batteries", "stock": 12, "min_required": 50},
    {"item": "USB-C Cables", "stock": 40, "min_required": 40},
    {"item": "Shipping Boxes", "stock": 0, "min_required": 100},
    {"item": "Packing Tape", "stock": 75, "min_required": 30},
    {"item": "Thermal Labels", "stock": 18, "min_required": 25},
    {"item": "Bubble Wrap Rolls", "stock": 9, "min_required": 10},
    {"item": "Barcode Scanners", "stock": 15, "min_required": 5},
]
def main():
    chk = True
    for row in warehouse:
        if row["stock"] < row["min_required"]:
            print(f"    {row["item"]}, needed {row["min_required"]-row["stock"]}")
            chk = False
    if chk:
        print("All items are sufficiently stocked.")