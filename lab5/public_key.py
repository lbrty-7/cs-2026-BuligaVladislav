import hashlib
import json
import math
import secrets
from pathlib import Path

P = int(
    "3231700607131100730015351347782516336248805713348907517458843413926"
    "980683413621000279205636264016468545855635793533081692882902308057347"
    "262527355474246124574102620252791657297286270630032526342821314576693"
    "141422365422094111134862999165747826803423055308634905063555771221918"
    "789033272956969612974385624174123623722519734640269185579776797682301"
    "462539793305801522685873076119753243646747585546071504389684494036613"
    "049769781285429595865959756705128385213278446852292550456827287911372"
    "009893187395914337417583782600027803497319855206060753323412260325468"
    "4088120031105907484281003994966956119696956248629032338072839127039"
)
G = 2
E = 65537
DEFAULT_MESSAGE = "Buliga Vladislav"
VALUES_FILE = Path(__file__).with_name("values_lab5.json")
SMALL_PRIMES = [p for p in range(3, 2000, 2) if all(p % d for d in range(3, int(p ** 0.5) + 1, 2))]


def is_probable_prime(n, rounds=40):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    for sp in SMALL_PRIMES:
        if n % sp == 0:
            return n == sp
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def random_prime(bits):
    while True:
        candidate = secrets.randbits(bits) | (0b11 << (bits - 2)) | 1
        if is_probable_prime(candidate):
            return candidate


def random_between(low, high):
    return low + secrets.randbelow(high - low + 1)


def message_to_int(message):
    for ch in message:
        if not 32 <= ord(ch) <= 126:
            raise ValueError(f"Invalid character {ch!r}. Use printable ASCII characters "
                             f"(letters without diacritics, digits, punctuation, space).")
    if not message:
        raise ValueError("The message is empty.")
    hex_text = message.encode("ascii").hex().upper()
    return hex_text, int(hex_text, 16)


def int_to_message(number):
    hex_text = format(number, "X")
    if len(hex_text) % 2:
        hex_text = "0" + hex_text
    return hex_text, bytes.fromhex(hex_text).decode("ascii", errors="replace")


def rsa_keys():
    while True:
        p, q = random_prime(1024), random_prime(1024)
        n, phi = p * q, (p - 1) * (q - 1)
        if p != q and n.bit_length() >= 2048 and math.gcd(E, phi) == 1:
            return {"p": p, "q": q, "n": n, "phi": phi, "e": E, "d": pow(E, -1, phi)}


def elgamal_keys():
    x = random_between(2, P - 2)
    return {"x": x, "y": pow(G, x, P)}


def elgamal_k():
    while True:
        k = random_between(2, P - 2)
        if math.gcd(k, P - 1) == 1:
            return k


def dh_secrets():
    return {"a": random_between(2, P - 2), "b": random_between(2, P - 2)}


def new_values():
    return {"rsa": rsa_keys(), "elgamal": {**elgamal_keys(), "k": elgamal_k()}, "dh": dh_secrets()}


def load_values():
    data = json.loads(VALUES_FILE.read_text())
    return {part: {k: int(v) for k, v in vals.items()} for part, vals in data.items()}


def save_values(values):
    VALUES_FILE.write_text(json.dumps({part: {k: str(v) for k, v in vals.items()}
                                       for part, vals in values.items()}, indent=1))


def rsa_run(m, keys):
    c = pow(m, keys["e"], keys["n"])
    m2 = pow(c, keys["d"], keys["n"])
    return {"c": c, "m2": m2}


def elgamal_run(m, keys):
    c1 = pow(G, keys["k"], P)
    c2 = (m * pow(keys["y"], keys["k"], P)) % P
    s = pow(c1, keys["x"], P)
    m2 = (c2 * pow(s, -1, P)) % P
    m3 = (c2 * pow(c1, P - 1 - keys["x"], P)) % P
    return {"c1": c1, "c2": c2, "s": s, "m2": m2, "m3": m3}


def dh_run(keys):
    A = pow(G, keys["a"], P)
    B = pow(G, keys["b"], P)
    k_alice = pow(B, keys["a"], P)
    k_bob = pow(A, keys["b"], P)
    secret_bytes = k_alice.to_bytes((P.bit_length() + 7) // 8, "big")
    aes_key = hashlib.sha256(secret_bytes).hexdigest().upper()
    return {"A": A, "B": B, "k_alice": k_alice, "k_bob": k_bob, "aes_key": aes_key}


def show(name, value, width=96):
    text = str(value)
    bits = f" ({value.bit_length()} bits)" if isinstance(value, int) else ""
    print(f"  {name}{bits} =")
    for i in range(0, len(text), width):
        print("    " + text[i:i + width])


def print_message(message):
    hex_text, m = message_to_int(message)
    print(f"\nMessage m = '{message}' ({len(message)} characters)")
    print("  ASCII codes (hex): " + " ".join(f"{ord(ch):02X}" for ch in message))
    print(f"  hexadecimal: {hex_text}")
    show("decimal m", m)
    return m


def rsa_menu(message, values):
    keys = values["rsa"]
    m = print_message(message)
    print("\n--- RSA: key generation ---")
    print("Step 1. Two random primes p and q of 1024 bits each:")
    show("p", keys["p"]); show("q", keys["q"])
    print("Step 2. n = p * q:")
    show("n", keys["n"])
    print("Step 3. phi(n) = (p - 1)(q - 1):")
    show("phi(n)", keys["phi"])
    print(f"Step 4. e = {keys['e']}, gcd(e, phi(n)) = {math.gcd(keys['e'], keys['phi'])}")
    print("Step 5. d = e^(-1) mod phi(n):")
    show("d", keys["d"])
    print(f"  check: (e * d) mod phi(n) = {keys['e'] * keys['d'] % keys['phi']}")
    print("Public key (e, n), private key (d, n).")
    if m >= keys["n"]:
        print("  Error: the message is too long; m must be smaller than n.")
        return
    r = rsa_run(m, keys)
    print("\n--- RSA: encryption c = m^e mod n ---")
    show("c", r["c"])
    print("\n--- RSA: decryption m = c^d mod n ---")
    show("m", r["m2"])
    hex_text, text = int_to_message(r["m2"])
    print(f"  hexadecimal: {hex_text}")
    print(f"  text: '{text}'   {'(equal to the original message)' if r['m2'] == m else '(DIFFERENT!)'}")


def elgamal_menu(message, values):
    keys = values["elgamal"]
    m = print_message(message)
    print("\n--- ElGamal: public parameters ---")
    show("p", P)
    print(f"  g = {G}")
    print("\n--- ElGamal: key generation ---")
    print("Step 1. Private key x, random, 1 < x < p - 1:")
    show("x", keys["x"])
    print("Step 2. Public key y = g^x mod p:")
    show("y", keys["y"])
    if m >= P:
        print("  Error: the message is too long; m must be smaller than p.")
        return
    r = elgamal_run(m, keys)
    print("\n--- ElGamal: encryption ---")
    print(f"Step 3. Random k, 1 < k < p - 1, gcd(k, p - 1) = {math.gcd(keys['k'], P - 1)}:")
    show("k", keys["k"])
    print("Step 4. c1 = g^k mod p:")
    show("c1", r["c1"])
    print("Step 5. c2 = m * y^k mod p:")
    show("c2", r["c2"])
    print("Cryptogram: (c1, c2).")
    print("\n--- ElGamal: decryption ---")
    print("Step 6. s = c1^x mod p (the same value as y^k mod p):")
    show("s", r["s"])
    print("Step 7. m = c2 * s^(-1) mod p:")
    show("m", r["m2"])
    print(f"  (the same result with m = c2 * c1^(p-1-x) mod p: {'yes' if r['m3'] == r['m2'] else 'no'})")
    hex_text, text = int_to_message(r["m2"])
    print(f"  hexadecimal: {hex_text}")
    print(f"  text: '{text}'   {'(equal to the original message)' if r['m2'] == m else '(DIFFERENT!)'}")


def dh_menu(values):
    keys = values["dh"]
    r = dh_run(keys)
    print("\n--- Diffie-Hellman: public parameters (known to everybody) ---")
    show("p", P)
    print(f"  g = {G}")
    print("\nStep 1. Alice chooses her secret a, Bob chooses his secret b (1 < a, b < p - 1):")
    show("a", keys["a"]); show("b", keys["b"])
    print("Step 2. Alice sends A = g^a mod p to Bob:")
    show("A", r["A"])
    print("Step 3. Bob sends B = g^b mod p to Alice:")
    show("B", r["B"])
    print("Step 4. Alice computes K = B^a mod p:")
    show("K (Alice)", r["k_alice"])
    print("Step 5. Bob computes K = A^b mod p:")
    show("K (Bob)", r["k_bob"])
    print(f"  The two keys are {'equal' if r['k_alice'] == r['k_bob'] else 'DIFFERENT!'}: g^(ab) mod p.")
    print("Step 6. The 256-bit AES key = SHA-256 of K (256 bytes, big-endian):")
    print(f"  AES-256 key = {r['aes_key']}")
    print(f"  ({len(r['aes_key']) * 4} bits)")


def read_choice(prompt, options):
    while True:
        choice = input(prompt).strip()
        if choice in options:
            return choice
        print(f"  Error: choose one of: {', '.join(options)}.")


def read_message():
    while True:
        raw = input(f"Message (Enter for '{DEFAULT_MESSAGE}'): ")
        message = raw or DEFAULT_MESSAGE
        try:
            message_to_int(message)
            return message
        except ValueError as e:
            print(f"  Error: {e}")


def main():
    values = load_values() if VALUES_FILE.exists() else new_values()
    if not VALUES_FILE.exists():
        save_values(values)
    while True:
        print("\n=== Public-key cryptography: RSA, ElGamal, Diffie-Hellman ===")
        print("1. RSA (n of 2048 bits)")
        print("2. ElGamal (p of 2048 bits, g = 2)")
        print("3. Diffie-Hellman key exchange for AES-256")
        print("4. Generate new random keys and secrets")
        print("0. Exit")
        choice = read_choice("Choose: ", ["1", "2", "3", "4", "0"])
        if choice == "0":
            break
        if choice == "1":
            rsa_menu(read_message(), values)
        elif choice == "2":
            elgamal_menu(read_message(), values)
        elif choice == "3":
            dh_menu(values)
        else:
            values = new_values()
            save_values(values)
            print("  New keys and secrets were generated and saved in values_lab5.json.")


if __name__ == "__main__":
    main()
