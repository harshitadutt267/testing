# test_only_non_compliant_cbc_iv.py
# Contains ONLY non-compliant CBC IV usage to trigger the rule

import time
import random
import os
from Crypto.Cipher import AES

# All these functions use predictable IVs and should trigger the rule

def bad_hardcoded_iv():
    key = b'16bytekey12345678'
    iv = b'1234567890123456'  # Hardcoded
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    return cipher

def bad_time_based_iv():
    key = b'16bytekey12345678'
    iv = str(time.time()).encode()[:16]  # Time-based
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    return cipher

def bad_random_module_iv():
    key = b'16bytekey12345678'
    iv = bytes([random.randint(0, 255) for _ in range(16)])  # random module
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    return cipher

def bad_zero_iv():
    key = b'16bytekey12345678'
    iv = b'\x00' * 16  # All zeros
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    return cipher

def bad_pattern_iv():
    key = b'16bytekey12345678'
    iv = b'ABCD' * 4  # Repeated pattern
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    return cipher

def bad_pid_iv():
    key = b'16bytekey12345678'
    iv = str(os.getpid()).encode().ljust(16, b'0')  # Process ID
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    return cipher

# Direct instantiation with bad IVs
cipher1 = AES.new(b'key1234567890123', AES.MODE_CBC, iv=b'staticiv12345678')
cipher2 = AES.new(b'key1234567890123', AES.MODE_CBC, iv=bytes([i for i in range(16)]))