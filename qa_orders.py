# The checkout boundary case most happy paths miss
# Cómo probar el límite de un cupón en el carrito
def eligible(cents):
    return type(cents) is int and cents >= 5000

for cents, expected in [(4999, False), (5000, True),
                        (5001, True), (None, False)]:
    assert eligible(cents) == expected

cart = [6000, 4500, 5000]
decisions = [eligible(amount) for amount in cart]
assert decisions == [True, False, True]
print(decisions)
