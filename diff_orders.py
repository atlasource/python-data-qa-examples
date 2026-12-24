# One inserted line can make every later row look different
# Cómo aislar una línea nueva sin marcar todo el archivo
from difflib import unified_diff

before = ["001,2", "007,4", "011,1"]
after = ["001,2", "003,5", "007,4", "011,1"]
patch = list(unified_diff(before, after, "old", "new",
                          n=1, lineterm=""))
added = [line[1:] for line in patch[2:] if line.startswith("+")]
assert added == ["003,5"]
print(added[0])
