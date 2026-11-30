import sys
import hashlib
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

# Hash 256 Function
def Hash_func(b):
    data = hashlib.sha256() 
    for _ in b:
        data.update(b)
    return data.digest()

# function returns the greatest common divisor between two numbers
def GCD(k, p):
    k, p = abs(k), abs(p)
    while p != 0:
        k, p = p, k % p
    return k

# function calculates the Extended Euclidian GCD between two numbers
def GCD_extended(a, b):
    if a == 0:
        return b, 0, 1
    gcd, x1, y1 = GCD_extended( b%a, a)
    x = y1 - (b // a) * x1
    y = x1
    return gcd, x, y

# function generates a random value for k
# and checks that the GCD between k and p-1 is exactly 1
# else it recalculates k
def Rand_value(p):
    k = secrets.randbelow(p-1) + 1
    gcd = GCD(k, p-1)
    if gcd != 1:
        k = Rand_value(p)
    return k

# Main Encruption function
def Encryption(message, r, k, x, p,):
    hash_mess = int.from_bytes(Hash_func(message), "big")
    x_times_r = x * r
    encrypt = (hash_mess - x_times_r) * Mult_inverse(k, p)
    return encrypt

# Function calculates the multiplicative inverse between two numbers
def Mult_inverse(k, p):
    gcd, x, _ = GCD_extended(k, p)
    if gcd != 1:
        raise ValueError("Cannot Proceed: inverse does not exist")
    return x % p

# function calculates r, the first half of the digital signature
def Calc_R(g, k, p):
    r = pow(g, k, p)
    with open("r.txt", "w") as f:
        f.write(str(r))
    return r

# function generates signature s, returns r, s
def Generate_Signature(g, p, x, m):
    k = Rand_value(p)
    r = Calc_R(g, k, p)
    s = Encryption(m, r, k, x, p)
    if s == 0:
        print("s == 1, recalculating")
        Generate_Signature(g, p, x, m)
    else:
        with open("s.txt", "w") as f:
            f.write(str(s))
        return r, s

# --------------------------------------------------------
str_p = "b59dd795 68817b4b 9f678982 2d22594f 376e6a9a bc024184 6de426e5 dd8f6edd ef00b465 f38f509b 2b183510 64704fe7 5f012fa3 46c5e2c4 42d7c99e ac79b2bc 8a202c98 327b9681 6cb80426 98ed3734 643c4c05 164e739c b72fba24 f6156b6f 47a7300e f778c378 ea301e11 41a6b25d 48f19242 68c62ee8 dd313474 5cdf7323"

str_g = "44ec9d52 c8f9189e 49cd7c70 253c2eb3 154dd4f0 8467a64a 0267c9de fe4119f2 e373388c fa350a4e 66e432d6 38ccdc58 eb703e31 d4c84e50 398f9f91 677e8864 1a2d2f61 57e2f4ec 538088dc f5940b05 3c622e53 bab0b4e8 4b1465f5 738f5496 64bd7430 961d3e5a 2e7bceb6 2418db74 7386a58f f267a993 9833beef b7a6fd68"

p = int(str_p.replace(" ", ""), 16)

g = int(str_g.replace(" ", ""), 16)

x = secrets.randbelow(p - 1) + 1

y = pow(g, x, p)
with open("y.txt", "w") as f:
    f.write(str(y))

f = open(sys.argv[1], "rb")
message = f.read()
f.close()

r, s = Generate_Signature(g, p, x, message)
#with open(sys.argv[1], "a") as f:
#    f.write(r, s)

