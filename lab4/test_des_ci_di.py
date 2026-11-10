from des_ci_di import PC1, compute_ci_di, group, key_to_bits, parse_kplus, permute, to_hex

PC2 = [
    14, 17, 11, 24, 1, 5, 3, 28, 15, 6, 21, 10,
    23, 19, 12, 4, 26, 8, 16, 7, 27, 20, 13, 2,
    41, 52, 31, 37, 47, 55, 30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53, 46, 42, 50, 36, 29, 32,
]

KEY_HEX = "133457799BBCDFF1"
KEY_BITS = [int(b) for ch in KEY_HEX for b in format(int(ch, 16), "04b")]
KPLUS = "1111000 0110011 0010101 0101111 0101010 1011001 1001111 0001111"
ROUND_KEYS = [
    "000110 110000 001011 101111 111111 000111 000001 110010",
    "011110 011010 111011 011001 110110 111100 100111 100101",
    "010101 011111 110010 001010 010000 101100 111110 011001",
    "011100 101010 110111 010110 110110 110011 010100 011101",
    "011111 001110 110000 000111 111010 110101 001110 101000",
    "011000 111010 010100 111110 010100 000111 101100 101111",
    "111011 001000 010010 110111 111101 100001 100010 111100",
    "111101 111000 101000 111010 110000 010011 101111 111011",
    "111000 001101 101111 101011 111011 011110 011110 000001",
    "101100 011111 001101 000111 101110 100100 011001 001111",
    "001000 010101 111111 010011 110111 101101 001110 000110",
    "011101 010111 000111 110101 100101 000110 011111 101001",
    "100101 111100 010111 010001 111110 101011 101001 000001",
    "010111 110100 001110 110111 111100 101110 011100 111010",
    "101111 111001 000110 001101 001111 010011 111100 001010",
    "110010 110011 110110 001011 000011 100001 011111 110101",
]


def test_kplus_from_the_reference_key():
    assert group(permute(KEY_BITS, PC1)) == KPLUS


def test_c0_d0_c1_d1_c16_d16():
    steps = compute_ci_di(parse_kplus(KPLUS), 16)
    assert group(steps[0][3]) == "1111000 0110011 0010101 0101111"
    assert group(steps[0][4]) == "0101010 1011001 1001111 0001111"
    assert "".join(map(str, steps[1][3])) == "1110000110011001010101011111"
    assert "".join(map(str, steps[1][4])) == "1010101011001100111100011110"
    assert "".join(map(str, steps[16][3])) == "1111000011001100101010101111"
    assert "".join(map(str, steps[16][4])) == "0101010101100110011110001111"


def test_all_round_keys_through_pc2():
    steps = compute_ci_di(parse_kplus(KPLUS), 16)
    for i in range(1, 17):
        c, d = steps[i][3], steps[i][4]
        assert group(permute(c + d, PC2), 6) == ROUND_KEYS[i - 1], f"K{i}"


def test_total_shift_is_28():
    assert compute_ci_di(parse_kplus(KPLUS), 16)[16][2] == 28


def test_hex_input_equals_binary_input():
    bits = parse_kplus(KPLUS)
    assert parse_kplus(to_hex(bits)) == bits
    assert to_hex(bits) == "F0CCAAF556678F"


def test_ascii_key():
    assert group(key_to_bits("A"*8)[:8], 8) == "01000001"


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
            print(f"{name}: passed")
