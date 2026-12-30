#!/usr/bin/env python3

import hashlib
import secrets

PWD_LGT = 10
NO_PASS = 10

with open("my_passwords.txt", "w") as file:
    for _ in range(NO_PASS):
        password = ''.join(secrets.choice("0123456789") for _ in range(PWD_LGT))
        hash_value = hashlib.md5(password.encode()).hexdigest()
        file.write(hash_value + "\n")

print("10 MD5-hashar har sparats i my_passwords.txt")
