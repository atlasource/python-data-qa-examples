# Make a random order fixture fail the same way twice
# Cómo reproducir un fallo con pedidos ficticios
from random import Random

def orders(seed, count):
    rng = Random(seed)
    for index in range(count):
        qty = rng.randint(1, 5)
        cents = rng.randint(100, 900)
        yield (f"TEST-{index}", qty, cents, qty * cents)

sample = list(orders(42, 20))
assert sample == list(orders(42, 20))
assert all(q * price == total for _, q, price, total in sample)
assert len({row[0] for row in sample}) == 20
print(len(sample))
