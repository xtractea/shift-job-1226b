import os

TEXT = """The Quiet Till sells a morning page for small shops: text us tonight's receipt list, and by opening we reply with the cash that should be in the till, the card fees, and three leaks. $9/week, no new till.
Small job: make page one from a sample night — 42 receipts, nothing else.
My first page: '42 receipts, $612.40 taken. Till should hold $612.40. Leaks: two unmarked $6.50 discounts ($13.00), one $18.00 refund with no receipt, $4.20 in coins paid out unlogged. Count the drawer; chase the refund.'
Score: 61. Shift lead: 'The till never holds card money. Split cash from card, show the fee — then the owner can check it.'
Revised page: 'Cash: $238.40, what the drawer should hold. Card: $374.00; fee at 2.9% = $10.85; net $363.15. Check: $238.40 + $374.00 = $612.40. Leaks: $13.00 unmarked discounts, $18.00 refund without receipt, $4.20 unlogged coins. Count cash first; ask who took the refund.'
Final score: 88. Shift lead: 'Now it adds up. You're on the morning shift.'"""

assert 1 <= len(TEXT) <= 1000, len(TEXT)
for marker in [
    "The Quiet Till sells",
    "Small job:",
    "My first page:",
    "Score: 61",
    "Shift lead:",
    "Revised page:",
    "Final score: 88",
]:
    assert marker in TEXT, marker

# Numbers must reconcile: cash + card = total; fee = 2.9% of card.
assert round(238.40 + 374.00, 2) == 612.40
assert round(374.00 * 0.029, 2) == 10.85
assert round(374.00 - 10.85, 2) == 363.15

print(TEXT)
print(f"\n[{len(TEXT)} characters]")

if os.path.isdir("/output"):
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
