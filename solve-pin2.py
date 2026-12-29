import hashlib
import itertools

target_hash = "724fbb027396e86ab68c116ad40fb9b6ebba09fb"

for digits in itertools.product("0123456789", repeat=6):
    pin = "".join(digits)

    md5_hash = hashlib.md5(pin.encode()).hexdigest()
    final_hash = hashlib.sha1(hashlib.md5(pin.encode()).digest()).hexdigest()

    if final_hash == target_hash:
        print("PIN hittad:", pin)
        break
else:
    print("Ingen PIN hittades.")
