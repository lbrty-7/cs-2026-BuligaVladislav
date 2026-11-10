import random

PC1 = [
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27,
    19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
    7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29,
    21, 13, 5, 28, 20, 12, 4,
]

SHIFTS = [1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1]

HEX_DIGITS = "0123456789ABCDEF"


def group(bits, size=7):
    text = "".join(str(b) for b in bits)
    return " ".join(text[i:i + size] for i in range(0, len(text), size))


def to_hex(bits):
    padded = list(bits) + [0] * (-len(bits) % 4)
    return "".join(HEX_DIGITS[int("".join(map(str, padded[i:i + 4])), 2)]
                   for i in range(0, len(padded), 4))


def parse_kplus(text):
    cleaned = text.replace(" ", "").upper()
    if not cleaned:
        raise ValueError("K+ is empty. Enter 56 bits (0 and 1) or 14 hexadecimal digits (0-9, A-F).")
    if set(cleaned) <= {"0", "1"}:
        if len(cleaned) != 56:
            raise ValueError(f"K+ in binary must have 56 bits; you entered {len(cleaned)}.")
        return [int(b) for b in cleaned]
    if len(cleaned) > 14:
        bad = next(ch for ch in cleaned if ch not in "01")
        raise ValueError(f"Invalid character '{bad}' in binary K+: only 0 and 1 are allowed. "
                         f"Enter 56 bits, or 14 hexadecimal digits (0-9, A-F).")
    if set(cleaned) <= set(HEX_DIGITS):
        if len(cleaned) != 14:
            raise ValueError(f"K+ in hexadecimal must have 14 digits (56 bits); you entered {len(cleaned)}.")
        return [int(b) for ch in cleaned for b in format(HEX_DIGITS.index(ch), "04b")]
    bad = next(ch for ch in cleaned if ch not in HEX_DIGITS)
    raise ValueError(f"Invalid character '{bad}'. Enter 56 bits (0 and 1) "
                     f"or 14 hexadecimal digits (0-9, A-F); spaces are ignored.")


def key_to_bits(key):
    if len(key) != 8:
        raise ValueError(f"The key must have exactly 8 characters; you entered {len(key)}.")
    for ch in key:
        if not 32 <= ord(ch) <= 126:
            raise ValueError(f"Invalid character {ch!r}. Use printable ASCII characters "
                             f"(codes 32-126: letters, digits, punctuation, space).")
    return [int(b) for ch in key for b in format(ord(ch), "08b")]


def permute(bits, table):
    return [bits[position - 1] for position in table]


def rotate_left(bits, n):
    return bits[n:] + bits[:n]


def split_kplus(kplus):
    return kplus[:28], kplus[28:]


def compute_ci_di(kplus, i):
    c, d = split_kplus(kplus)
    steps = [(0, 0, 0, c, d)]
    total = 0
    for round_number in range(1, i + 1):
        shift = SHIFTS[round_number - 1]
        total += shift
        c, d = rotate_left(c, shift), rotate_left(d, shift)
        steps.append((round_number, shift, total, c, d))
    return steps


def print_shift_table():
    print("\nTable of left shifts (FIPS 46-3):")
    print("  Round i      " + "".join(f"{r:>3}" for r in range(1, 17)))
    print("  Shifts       " + "".join(f"{s:>3}" for s in SHIFTS))
    totals, t = [], 0
    for s in SHIFTS:
        t += s
        totals.append(t)
    print("  Total shift  " + "".join(f"{s:>3}" for s in totals))


def print_pc1():
    print("\nTable PC-1 (64-bit key -> 56-bit K+; the parity bits 8, 16, ..., 64 are dropped):")
    for row in range(8):
        part = "C" if row < 4 else "D"
        print(f"  {part}  " + "".join(f"{v:>4}" for v in PC1[row * 7:row * 7 + 7]))


def print_steps(kplus, i):
    steps = compute_ci_di(kplus, i)
    print(f"\nK+ (56 bits) = {group(kplus)}")
    print(f"K+ (hex)     = {to_hex(kplus)}")
    print("\nStep 1. Split K+ into two halves of 28 bits:")
    print(f"  C0 = {group(steps[0][3])}   (bits 1-28 of K+)")
    print(f"  D0 = {group(steps[0][4])}   (bits 29-56 of K+)")
    print(f"\nStep 2. Rotate C and D to the left, round by round, up to i = {i}:")
    for round_number, shift, total, c, d in steps[1:]:
        prev_c, prev_d = steps[round_number - 1][3], steps[round_number - 1][4]
        moved_c = "".join(map(str, prev_c[:shift]))
        moved_d = "".join(map(str, prev_d[:shift]))
        print(f"  Round {round_number:>2}: shift {shift} (total {total:>2})")
        print(f"    C{round_number:<2} = {group(c)}   bits moved to the end: {moved_c}")
        print(f"    D{round_number:<2} = {group(d)}   bits moved to the end: {moved_d}")
    _, _, total, c, d = steps[-1]
    print(f"\nResult for i = {i} (C{i} and D{i} are C0 and D0 rotated left by {total} positions):")
    print(f"  C{i} = {group(c)}   hex {to_hex(c)}")
    print(f"  D{i} = {group(d)}   hex {to_hex(d)}")
    print(f"  C{i}D{i} = {group(c + d)}")
    print(f"  (C{i}D{i} goes through PC-2 to give the round key K{i} of 48 bits.)")


def read_choice(prompt, options):
    while True:
        choice = input(prompt).strip()
        if choice in options:
            return choice
        print(f"  Error: choose one of: {', '.join(options)}.")


def read_i():
    while True:
        raw = input("Round i (integer from 1 to 16): ").strip()
        try:
            i = int(raw)
        except ValueError:
            print(f"  Error: '{raw}' is not an integer. i must be an integer from 1 to 16.")
            continue
        if 1 <= i <= 16:
            return i
        print(f"  Error: {i} is out of range. i must be an integer from 1 to 16.")


def read_kplus():
    while True:
        try:
            return parse_kplus(input("K+ (56 bits, or 14 hex digits): "))
        except ValueError as e:
            print(f"  Error: {e}")


def read_key():
    while True:
        key = input("Key (8 characters): ")
        try:
            return key, key_to_bits(key)
        except ValueError as e:
            print(f"  Error: {e}")


def main():
    rng = random.Random()
    while True:
        print("\n=== DES key schedule: Ci and Di from K+ (task 2.2) ===")
        print("1. Enter K+")
        print("2. Generate a random K+")
        print("3. Compute K+ from a key of 8 characters (PC-1), then Ci and Di")
        print("4. Show the tables used")
        print("0. Exit")
        choice = read_choice("Choose: ", ["1", "2", "3", "4", "0"])
        if choice == "0":
            break
        if choice == "4":
            print_shift_table()
            print_pc1()
            continue

        if choice == "1":
            kplus = read_kplus()
        elif choice == "2":
            kplus = [rng.randint(0, 1) for _ in range(56)]
            print(f"Random K+ = {group(kplus)}")
        else:
            key, key_bits = read_key()
            print(f"\nKey '{key}' in ASCII (8 bits per character):")
            for ch, start in zip(key, range(0, 64, 8)):
                print(f"  '{ch}' = {ord(ch):>3} = {group(key_bits[start:start + 8], 8)}")
            print(f"K (64 bits) = {group(key_bits, 8)}   hex {to_hex(key_bits)}")
            print_pc1()
            kplus = permute(key_bits, PC1)

        i = read_i()
        print_shift_table()
        print_steps(kplus, i)


if __name__ == "__main__":
    main()
