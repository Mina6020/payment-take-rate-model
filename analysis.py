"""Illustrative payment revenue sensitivity."""
for label, volume, bps in [("Base", 1e9, 10), ("Pricing pressure", 1.2e9, 7), ("Upside", 1.2e9, 12)]:
    print(f"{label}: USD {volume * bps / 10000:,.0f}")
