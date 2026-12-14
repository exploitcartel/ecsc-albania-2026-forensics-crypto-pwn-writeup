"""Zechen Tresor: local model of the Shamir + RSA vault protocol from my notes (NOT the real server).
Shares are lambda_i * f(x_i) mod phi with integer Lagrange coefficients lambda_i at 0; sum(lambda_i) = 1, so sum(shares) = d (mod phi).
The flag is a local test value (my notes do not contain the real one)."""
import random
from fractions import Fraction
rnd = random.Random(11)
def is_prime(n):
    if n < 4: return n in (2, 3)
    if n % 2 == 0: return False
    d, r = n - 1, 0
    while d % 2 == 0: d //= 2; r += 1
    for _ in range(30):
        x = pow(rnd.randrange(2, n - 1), d, n)
        if x in (1, n - 1): continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
def prime(bits):
    while True:
        c = rnd.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime(c): return c
def lagrange_at_zero(xs):
    out = []
    for i, xi in enumerate(xs):
        l = Fraction(1)
        for j, xj in enumerate(xs):
            if i != j: l *= Fraction(xj, xj - xi)
        assert l.denominator == 1; out.append(int(l))
    return out
FLAG = b'ECSC_AL{local_sample_flag_not_the_real_one}'
p, q = prime(512), prime(512); n = p * q; phi = (p - 1) * (q - 1); e = 65537; d = pow(e, -1, phi)
enc_flag = pow(int.from_bytes(FLAG, 'big'), e, n)
print('Lagrange coefficients at 0 (integers) and their sum:')
for k in range(2, 7):
    c = lagrange_at_zero(list(range(1, k + 1))); print(f'  n_ops={k - 1}: {c}  sum = {sum(c)}')
def setup(n_ops):                                  # the server gives one share to itself and one to each operator
    xs = list(range(1, n_ops + 2)); lam = lagrange_at_zero(xs); coeffs = [d] + [rnd.randrange(phi) for _ in range(n_ops)]
    f = lambda x: sum(c * x ** i for i, c in enumerate(coeffs)) % phi
    return [l * f(x) % phi for l, x in zip(lam, xs)]
shares = setup(1); server_share, your_share = shares[0], shares[1]
print(f'\nn_ops = 1: sum of shares = d (mod phi): {(server_share + your_share) % phi == d}')
partial = pow(enc_flag, server_share, n)           # what the server returns for "partial decrypt enc_flag"
flag_int = partial * pow(enc_flag, your_share, n) % n
print('flag =', flag_int.to_bytes((flag_int.bit_length() + 7) // 8, 'big').decode())
