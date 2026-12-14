"""Creates a sample RIMS-ECC style instance on the smooth-order curve found by find_smooth_curve.c (p=16777259, order 16771860).
This curve is much smaller than the one in the notes. usage: gen_instance.py <out.json>"""
import hashlib, json, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ecclib import *
p, a, b, N = 16777259, 5505673, 14178823, 16771860
f = {}; m = N; q = 2
while m > 1:
    while m % q == 0: f[q] = f.get(q, 0) + 1; m //= q
    q += 1
rnd = random.Random(2026)
while True:
    G = rand_point(a, b, p, rnd)
    if mul(N, G, a, p) is None and all(mul(N // q, G, a, p) is not None for q in f): break
d = rnd.randrange(2 ** 20, N); Q = mul(d, G, a, p)
flag = b'ECSC_AL{cc63295ce401416fbb2976dd5c3b81d0}'; key = hashlib.sha256(str(d).encode()).digest()
ct = bytes(c ^ key[i % 32] for i, c in enumerate(flag))
json.dump({'p': p, 'a': a, 'b': b, 'n': N, 'factors': sorted(f.items()), 'G': G, 'Q': Q, 'ct': ct.hex(), 'private_key_for_checking_only': d}, open(sys.argv[1], 'w'), indent=1)
print('n =', N, '=', ' * '.join(f'{q}^{e}' for q, e in sorted(f.items())))
