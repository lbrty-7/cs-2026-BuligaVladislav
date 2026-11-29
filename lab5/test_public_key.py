import math

from public_key import (DEFAULT_MESSAGE, E, G, P, dh_run, elgamal_run, int_to_message,
                        is_probable_prime, load_values, message_to_int, rsa_run)


def test_message_conversion():
    hex_text, m = message_to_int(DEFAULT_MESSAGE)
    assert hex_text == "42756C69676120566C616469736C6176"
    assert m == 88338745305441655348408804583450370422
    assert int_to_message(m)[1] == DEFAULT_MESSAGE


def test_given_p_is_a_2048_bit_safe_prime():
    assert P.bit_length() == 2048
    assert is_probable_prime(P) and is_probable_prime((P - 1) // 2)


def test_textbook_rsa_example():
    p, q, e = 61, 53, 17
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    assert d == 2753
    assert pow(65, e, p * q) == 2790 and pow(2790, d, p * q) == 65


def test_rsa_with_the_report_keys():
    k = load_values()["rsa"]
    assert is_probable_prime(k["p"]) and is_probable_prime(k["q"])
    assert k["n"] == k["p"] * k["q"] and k["n"].bit_length() >= 2048
    assert k["e"] == E and math.gcd(E, k["phi"]) == 1 and E * k["d"] % k["phi"] == 1
    m = message_to_int(DEFAULT_MESSAGE)[1]
    assert rsa_run(m, k)["m2"] == m


def test_elgamal_with_the_report_keys():
    k = load_values()["elgamal"]
    assert k["y"] == pow(G, k["x"], P) and math.gcd(k["k"], P - 1) == 1
    m = message_to_int(DEFAULT_MESSAGE)[1]
    r = elgamal_run(m, k)
    assert r["m2"] == m and r["m3"] == m


def test_diffie_hellman_gives_the_same_256_bit_key():
    r = dh_run(load_values()["dh"])
    assert r["k_alice"] == r["k_bob"]
    assert len(r["aes_key"]) * 4 == 256


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
            print(f"{name}: passed")
