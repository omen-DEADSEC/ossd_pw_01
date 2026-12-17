from decimal import Decimal, ROUND_HALF_UP

PAISA = Decimal("0.1")

def to_money(value):
    return Decimal(value).quantize(PAISA, rounding=ROUND_HALF_UP)

def add_tax_tip(bill: int, tax_percent, tip_percent):
    tax = Decimal(tax_percent) / 100
    after_tax = to_money(bill * (1 + tax))
    tip = Decimal(tip_percent) / 100
    return to_money(after_tax * (1 + tip))

result = add_tax_tip(Decimal("1000"), "16", "10")
print(f"Total bill after 16% tax and 10% tip: Rs{result}") 