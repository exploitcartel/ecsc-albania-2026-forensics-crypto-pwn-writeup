"""Pohlig-Hellman for the sample RIMS-ECC instance. usage: solve_ph.py <instance.json> (the private key field is never read)"""
import hashlib, json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ecclib import *
I = json.load(open(sys.argv[1])); p, a, n = I['p'], I['a'], I['n']; G, Q = tuple(I['G']), tuple(I['Q']); factors = I['factors']
print(f'curve: y^2 = x^3 + {a}x + {I["b"]} over F_{p}'); print(f'order n = {n} = ' + ' * '.join(f'{q}^{e}' for q, e in factors))
print(f'G = {G}\nQ = {Q}')
res = []
for q, e in factors:
    qe = q ** e; h = n // qe; g = mul(h, G, a, p); y = mul(h, Q, a, p); gam = mul(q ** (e - 1), g, a, p)
    table = {}; R = None
    for j in range(q): table[R] = j; R = add(R, gam, a, p)
    x = 0
    for k in range(e):
        hk = mul(q ** (e - 1 - k), add(y, neg(mul(x, g, a, p), p), a, p), a, p); x += table[hk] * q ** k
    res.append((x, qe)); print(f'  d mod {qe:<8} (= {q}^{e}) -> {x}')
d = 0
for r, m in res:
    Mi = n // m; d += r * Mi * pow(Mi, -1, m)
d %= n; print(f'CRT: d = {d}'); print(f'check d*G == Q: {mul(d, G, a, p) == Q}')
key = hashlib.sha256(str(d).encode()).digest(); ct = bytes.fromhex(I['ct'])
print(bytes(c ^ key[i % 32] for i, c in enumerate(ct)).decode())
