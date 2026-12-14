from jelszogenerator import *

assert len(jelszo_generalas(12, [KISBETU])) == 12
assert len(jelszo_generalas(40, [KISBETU, SZAM])) == 40
assert all(c in KISBETU for c in jelszo_generalas(20, [KISBETU]))
for _ in range(200):
    j = jelszo_generalas(12, [KISBETU, NAGYBETU, SZAM, KULONLEGES])
    assert any(c in KISBETU for c in j)
    assert any(c in NAGYBETU for c in j)
    assert any(c in SZAM for c in j)
    assert any(c in KULONLEGES for c in j)
assert jelszo_generalas(16, [KISBETU, NAGYBETU]) != jelszo_generalas(16, [KISBETU, NAGYBETU])
try:
    jelszo_generalas(12, [])
    assert False
except ValueError:
    pass
print("Minden teszt sikeres!")