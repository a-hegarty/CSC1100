import sys
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

def Hash_func(b, n):

    data = hashlib.sha256() # produces 512 bit key, which causes error when encrypting in ECB mode
    for _ in range(n):
        data.update(b)
    return data.digest()