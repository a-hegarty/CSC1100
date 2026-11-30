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
with open(sys.argv[1], "a") as f:
    f.write("{}{}".format(r, s))

122884225484987345316580649119777143652231542247855615565490757437812976255055752656725169582922256607687963361984249158661144067645500156271586670197465047492105344310343095986540031264707398912002490863639731671025555728108914678589896258973020902433925128501266368637426018259313922696966444991721301874274-221056233834072913710344254029430812801986249815651832281421042991391004219110134074227706461226070719016425561267870193410517129564288640266512267893281643620472392350453618320848212948249694404318147761668740660594765199215128570759237075196238176564345332718438199922474828698663155733278954852128773235712454651945532789560722533247889647246829266731537680232445160740176153746487365658320823588925686316358601741512190424035227595693425379950660521675124390204298722696418456595505849113248306517382092212437302901791267589920231314069320315304722904770760445396224855588477885732043996795428499278026395383363494862584180366539469228302870196212479026244966956053448410834671520600995779526174385654948157658066409972128951512139265391721518160594546155723139456276346318009904069591858318555693670621497735598827843356827144663213474488608904561332112466822970880965108577191231101847505837732053876860444864616716479