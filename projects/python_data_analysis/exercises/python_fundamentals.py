"""Small interview-friendly Python fundamentals examples."""
prices=[2.5, 4.0, 7.5]; product=("MUG", "HOME"); stock={"MUG": 120, "PLATE": 80}
total=sum(prices)
if total > 10: price_band="high"
else: price_band="standard"
for name, units in stock.items(): print(f"{name}: {units} units")
def revenue(quantity: float, unit_price: float) -> float: return quantity * unit_price
assert revenue(3, 2.5) == 7.5
print({"total": total, "band": price_band, "product_tuple": product})
