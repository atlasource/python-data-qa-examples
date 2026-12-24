# A missing JSON key and a null value need different tests
# Una clave ausente y un valor nulo requieren pruebas distintas
import json

missing = object()

def note(payload):
    value = json.loads(payload).get("note", missing)
    if value is missing:
        return "keep"
    if value is None:
        return "clear"
    if not isinstance(value, str):
        raise TypeError("note must be text or null")
    return "write " + repr(value)

cases = ['{}', '{"note":null}', '{"note":""}']
actual = [note(case) for case in cases]
assert actual == ["keep", "clear", "write ''"]
print(" / ".join(actual))
