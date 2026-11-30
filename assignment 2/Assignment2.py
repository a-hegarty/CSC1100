import sys
import hashlib
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

def Hash_func(b):
    data = hashlib.sha256() 
    for _ in b:
        data.update(b)
    return data.digest()

def Secret_key(p):
    x = secrets.randbelow(p - 1) + 1
    return x

def Public_key(g, x, p):
   y = pow(g, x, p)
   return y

def GCD(k, p):
    k, p = abs(k), abs(p)
    while p != 0:
        k, p = p, k % p
    return k

def GCD_extended(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = GCD_extended( b%a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

def Rand_value(p):
    k = secrets.randbelow(p-1) + 1
    gcd = GCD(k, p-1)
    if gcd != 1:
        k = Rand_value(p)
    return k

def Encryption(message, r, k, x, p,):
    hash_mess = Hash_func(message)
    (hash_mess - (x * r)) * Mult_inverse(k, p)
    return hash_mess

def Mult_inverse(k, p):
    gcd, x, _ = GCD_extended(k, p)
    if gcd != 1:
        raise ValueError("Cannot Proceed: inverse does not exist")
    return x % p

# --------------------------------------------------------
str_p = "b59dd795 68817b4b 9f678982 2d22594f 376e6a9a bc024184 6de426e5 dd8f6edd ef00b465 f38f509b 2b183510 64704fe7 5f012fa3 46c5e2c4 42d7c99e ac79b2bc 8a202c98 327b9681 6cb80426 98ed3734 643c4c05 164e739c b72fba24 f6156b6f 47a7300e f778c378 ea301e11 41a6b25d 48f19242 68c62ee8 dd313474 5cdf7323"

str_g = "44ec9d52 c8f9189e 49cd7c70 253c2eb3 154dd4f0 8467a64a 0267c9de fe4119f2 e373388c fa350a4e 66e432d6 38ccdc58 eb703e31 d4c84e50 398f9f91 677e8864 1a2d2f61 57e2f4ec 538088dc f5940b05 3c622e53 bab0b4e8 4b1465f5 738f5496 64bd7430 961d3e5a 2e7bceb6 2418db74 7386a58f f267a993 9833beef b7a6fd68"

p = int(str_p.replace(" ", ""), 16)

g = int(str_g.replace(" ", ""), 16)

x = Secret_key(p)

y = Public_key(g, x, p)

k = secrets.randbelow(p-1) + 1
if GCD(k, p-1) != 1:
    k = Rand_value(p)

r = pow(g, k, p)
with open("r.txt", "w") as f:
    f.write(str(r))

