# Report on laboratory work no. 4

**Course:** Cryptography and Security  
**Topic:** Block Ciphers. The DES Algorithm (task 2.2)  
**Done by:** st. gr. FAF-243, Buliga Vladislav  
**Checked by:** Zaica Maia, asist. univ.  
Chișinău, 2026

---


## 1 AIM OF THE WORK


### 1.1 Purpose of the laboratory work

The purpose of this laboratory work is to study the block ciphers and the Data Encryption Standard (DES), and to implement one element of the DES algorithm with all its intermediate steps. The element implemented here belongs to the key schedule: from the 56-bit key K+, the program computes the halves C_i and D_i that are used to build the round key of round i. Because the whole algorithm is discussed at the defence of the work, the theoretical part of the report describes the complete DES, and the program is checked against a complete reference example.


### 1.2 Problem statement

**Tasks of the laboratory work:**

- study the teaching materials on block ciphers and DES (FIPS 46 and FIPS 46-3);
- write a program that implements one element of the DES algorithm, chosen by the formula task number = n mod 11, where n is the number of the student in the group list;
- display on the screen the tables that are used and all the intermediate steps;
- allow the input data to be entered by the user or generated randomly.

The author is number 2 in the group list, and 2 mod 11 = 2, so this report solves task 2.2: given K+ of the DES algorithm, determine C_i and D_i for a given i. The program is written in Python 3 and uses only the standard library.


## 2 THEORETICAL BACKGROUND


### 2.1 Block Ciphers and DES

A block cipher encrypts the message in blocks of a fixed length, and every block is transformed as a whole by a key-dependent function. The Caesar, monoalphabetic and Vigenère ciphers of the previous works transformed one letter at a time; a block cipher mixes all the bits of a block together, so that every output bit depends on every input bit and on every key bit.

DES was developed by IBM from its earlier cipher LUCIFER and adopted by the US National Bureau of Standards in 1977 as FIPS 46; the last revision is FIPS 46-3 (1999). DES encrypts blocks of 64 bits with a key of 64 bits, of which only 56 are used: every eighth bit (bits 8, 16, ..., 64) is a parity bit. It is a Feistel cipher with 16 rounds. The same algorithm is used for encryption and decryption; decryption only applies the round keys in the reverse order, from K16 to K1.


### 2.2 The Structure of DES

The encryption of one 64-bit block M has the following steps.

- The initial permutation IP rearranges the 64 bits of the block.
- The result is split into two halves of 32 bits, L0 (the left one) and R0 (the right one).
- For i = 1, ..., 16 a round is applied: L_i = R_(i−1) and R_i = L_(i−1) ⊕ f(R_(i−1), K_i), where ⊕ is the bitwise XOR and K_i is the 48-bit round key.
- After round 16 the two halves are swapped, giving R16L16, and the final permutation IP^(−1), the inverse of IP, gives the ciphertext C.

In every round only the right half passes through the function f, and its output is added to the left half with XOR. This is why the round can always be inverted, even if f itself cannot: knowing L_i and R_i, we get R_(i−1) = L_i and L_(i−1) = R_i ⊕ f(L_i, K_i).


### 2.3 The Round Function f

The function f(R, K) takes the 32-bit right half and the 48-bit round key and returns 32 bits:

- the expansion E turns the 32 bits of R into 48 bits by repeating 16 of them;
- the result is added to K_i with XOR, and the 48 bits are cut into eight blocks B1, ..., B8 of 6 bits;
- each block B_j enters its own substitution box S_j, which returns 4 bits: the first and the last bit of B_j give the row (0 to 3) and the four middle bits give the column (0 to 15) of the table S_j;
- the 32 output bits S1(B1)...S8(B8) are rearranged by the permutation P.

The S-boxes are the only non-linear part of DES, and the security of the algorithm depends on them. The expansion and the permutation P spread every bit over several S-boxes of the next round, so that after a few rounds every output bit depends on all the input bits.


### 2.4 The Key Schedule

The 16 round keys are obtained from the 64-bit key K in four steps.

- The permuted choice PC-1 selects 56 of the 64 bits (it drops the parity bits) and rearranges them. The result is K+.
- K+ is split into two halves of 28 bits: C0 is formed by bits 1–28 of K+ and D0 by bits 29–56.
- For i = 1, ..., 16, C_i and D_i are obtained from C_(i−1) and D_(i−1) by a circular left shift by 1 or 2 positions, given by the table of shifts: 1, 1, 2, 2, 2, 2, 2, 2, 1, 2, 2, 2, 2, 2, 2, 1. In a circular shift the bits that leave the half on the left enter it again on the right.
- The permuted choice PC-2 selects 48 of the 56 bits of C_iD_i and gives the round key K_i.

The shifts add up to 4 × 1 + 12 × 2 = 28, which is exactly the length of a half. So C16 = C0 and D16 = D0, and the schedule returns to its starting point. Because the halves are rotated, each bit of the key takes different positions in different rounds and enters different S-boxes; every key bit is used in about 14 of the 16 round keys. For decryption the same values are produced with right shifts, in the reverse order. Since the shifts are cumulative, C_i and D_i can also be computed directly by rotating C0 and D0 by the total shift of round i.

The task of this laboratory work, task 2.2, is the third step of the key schedule: from K+, compute C_i and D_i for a given round i.


### 2.5 Reference Example and Security

The example of J. Orlin Grabbe, "The DES Algorithm Illustrated", encrypts the block M = 0123456789ABCDEF with the key K = 133457799BBCDFF1 and gives C = 85E813540F0AB405, showing every intermediate value. It is used in this work to check the program: K+, C0, D0, every C_i and D_i, and through PC-2 every round key K1, ..., K16 must coincide with the values of the example.

The key of DES has only 56 bits, so there are 2^56 ≈ 7.2 × 10^16 keys. In 1998 the machine Deep Crack of the Electronic Frontier Foundation, which cost less than 250 000 dollars, found a DES key by exhaustive search in 56 hours. DES was then replaced by Triple DES, which encrypts each block three times with two or three keys, and since 2001 by AES. A few keys are weak: if all the bits of C0 are equal and all the bits of D0 are equal, the rotations do not change them, all 16 round keys are the same, and encryption and decryption become the same operation.


## 3 IMPLEMENTATION

The program is a Python 3 console application with a menu. A separate file contains automatic tests that check the program against the reference example.

*Listing 3.1 – Structure of the project*

```
lab4/
├── des_ci_di.py        tables, input, rotations, display, menu
├── test_des_ci_di.py   tests against the example of Grabbe (PC-2 used here)
├── screenshots/        results of the program
└── report.md           this report
```

*Listing 3.2 – Running the program and the tests*

```
python3 des_ci_di.py
python3 test_des_ci_di.py
```


### 3.1 The Tables

*Listing 3.3 – The table of shifts and PC-1*

```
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
```

SHIFTS is the table of left shifts of FIPS 46-3, and it is the only table needed by task 2.2. PC1 is used by menu option 3, which computes K+ from a key of 8 characters, so that the whole way from the key to C_i and D_i can be followed. Both tables are printed by the program: the table of shifts together with the cumulative shifts before every computation, and PC-1 when it is used. The numbers in a permutation table are positions of bits, counted from 1.


### 3.2 Reading K+

*Listing 3.4 – Parsing K+*

```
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
```

K+ can be entered in two forms: 56 binary digits, which may be grouped by spaces as in FIPS 46-3, or 14 hexadecimal digits, each of which stands for 4 bits. The bits are stored as a list of 0 and 1, so that the positions of the tables can be applied directly. Every error message says what is wrong and which form is expected. Menu option 2 generates a random K+ of 56 bits, and option 3 builds the 64-bit key from 8 ASCII characters (8 bits each, codes 32–126) and applies PC-1.


### 3.3 Computing C_i and D_i

*Listing 3.5 – Rotations and the computation of C_i and D_i*

```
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
```

split_kplus implements step 2 of the key schedule: the first 28 bits form C0 and the last 28 bits form D0. rotate_left implements the circular left shift with list slices: bits[n:] is the half without its first n bits, and bits[:n] are the n bits that are moved to the end. compute_ci_di applies the shifts of rounds 1 to i in order and keeps every intermediate pair, so that all the steps can be displayed, together with the shift of the round and the total shift. permute applies a permutation table; the index is position − 1 because the tables count from 1 and Python counts from 0.


### 3.4 Displaying the Steps

The function print_steps prints K+ in groups of 7 bits and in hexadecimal, then C0 and D0, then for every round from 1 to i the shift, the total shift, C_j, D_j and the bits that were moved from the beginning to the end. At the end it prints C_i and D_i in binary and hexadecimal and their concatenation C_iD_i, which is the input of PC-2 for the round key K_i. The number i is read in a loop and must be an integer from 1 to 16.


## 4 RESULTS


### 4.1 Verification with the Reference Example

The reference key K = 133457799BBCDFF1 gives, through PC-1, K+ = 1111000 0110011 0010101 0101111 0101010 1011001 1001111 0001111 (F0CCAAF556678F in hexadecimal), the same as in the example of Grabbe. Table 4.1 gives the values computed by the program for all rounds. The last column was obtained in the tests by applying PC-2 to C_iD_i; all 16 round keys coincide with the values of the reference example, which confirms every C_i and D_i, since a single wrong bit in C_i or D_i would change K_i.

*Table 4.1 – C_i, D_i and K_i for the reference key (hexadecimal)*

| i | Shift | Total | C_i | D_i | K_i = PC-2(C_iD_i) |
|---|---|---|---|---|---|
| 0 | – | 0 | F0CCAAF | 556678F | – |
| 1 | 1 | 1 | E19955F | AACCF1E | 1B02EFFC7072 |
| 2 | 1 | 2 | C332ABF | 5599E3D | 79AED9DBC9E5 |
| 3 | 2 | 4 | 0CCAAFF | 56678F5 | 55FC8A42CF99 |
| 4 | 2 | 6 | 332ABFC | 599E3D5 | 72ADD6DB351D |
| 5 | 2 | 8 | CCAAFF0 | 6678F55 | 7CEC07EB53A8 |
| 6 | 2 | 10 | 32ABFC3 | 99E3D55 | 63A53E507B2F |
| 7 | 2 | 12 | CAAFF0C | 678F556 | EC84B7F618BC |
| 8 | 2 | 14 | 2ABFC33 | 9E3D559 | F78A3AC13BFB |
| 9 | 1 | 15 | 557F866 | 3C7AAB3 | E0DBEBEDE781 |
| 10 | 2 | 17 | 55FE199 | F1EAACC | B1F347BA464F |
| 11 | 2 | 19 | 57F8665 | C7AAB33 | 215FD3DED386 |
| 12 | 2 | 21 | 5FE1995 | 1EAACCF | 7571F59467E9 |
| 13 | 2 | 23 | 7F86655 | 7AAB33C | 97C5D1FABA41 |
| 14 | 2 | 25 | FE19955 | EAACCF1 | 5F43B7F2E73A |
| 15 | 2 | 27 | F866557 | AAB33C7 | BF918D3D3F0A |
| 16 | 1 | 28 | F0CCAAF | 556678F | CB3D8B0E17F5 |

The last row confirms the property of section 2.4: after the total shift of 28 positions, C16 = C0 and D16 = D0.

*Listing 4.1 – Running the tests*

```
test_kplus_from_the_reference_key: passed
test_c0_d0_c1_d1_c16_d16: passed
test_all_round_keys_through_pc2: passed
test_total_shift_is_28: passed
test_hex_input_equals_binary_input: passed
test_ascii_key: passed
```


### 4.2 Computing C_3 and D_3

K+ of the reference example was entered in binary with i = 3 (figure 4.1). The program printed the table of shifts, split K+ into C0 and D0 and applied the shifts 1, 1 and 2. In round 1 the first bit of C0, 1, moved to the end; in round 3 the two bits 11 moved together. The result C3 = 0000110 0110010 1010101 1111111 and D3 = 0101011 0011001 1110001 1110101 is C0 and D0 rotated left by 4 positions, and it is the same as in the reference example.

![Figure 4.1 – C3 and D3 for the reference K+](screenshots/fig1_reference_i3.png)

*Figure 4.1 – C3 and D3 for the reference K+*

For i = 16 the program shows all the rounds (figure 4.2); C16 and D16 are equal to C0 and D0.

![Figure 4.2 – All 16 rounds for the reference K+](screenshots/fig2_reference_i16.png)

*Figure 4.2 – All 16 rounds for the reference K+*


### 4.3 K+ from a Key of 8 Characters and a Random K+

With option 3 the key "security" was entered (figure 4.3). The program showed the ASCII code of every character in 8 bits, the 64-bit key 7365637572697479, the table PC-1, and then C_i and D_i for i = 2. Option 2 generated a random K+ and computed C5 and D5 (figure 4.4).

![Figure 4.3 – K+ from the key "security" and C2, D2](screenshots/fig3_from_key.png)

*Figure 4.3 – K+ from the key "security" and C2, D2*

![Figure 4.4 – A random K+ and C5, D5](screenshots/fig4_random.png)

*Figure 4.4 – A random K+ and C5, D5*


### 4.4 Invalid Input and the Tables

The program was given invalid values (figure 4.5): the menu choice 7, a K+ of only 4 bits, a binary K+ with the digit 2, a hexadecimal K+ with the letter G, an empty K+, the round numbers 0, 17 and "abc", and the keys "secret" (6 characters) and "cheie ăb" (a non-ASCII character). Each time the program explained the error and asked again. Option 4 prints the two tables (figure 4.6).

![Figure 4.5 – Invalid input](screenshots/fig5_invalid_input.png)

*Figure 4.5 – Invalid input*

![Figure 4.6 – The tables used](screenshots/fig6_tables.png)

*Figure 4.6 – The tables used (option 4)*


## CONCLUSION

In this laboratory work I studied the DES algorithm and implemented task 2.2, the computation of C_i and D_i from K+ for a given round. The program splits K+ into the halves C0 and D0 of 28 bits and rotates each of them to the left by the number of positions given by the table of shifts, printing the table, every round, the bits that move to the end and the result in binary and hexadecimal. K+ can be entered in binary or hexadecimal, generated randomly, or computed from a key of 8 characters with PC-1.

The program was checked against the complete example of J. Orlin Grabbe: K+, C0, D0 and all the values C_i and D_i coincide, and applying PC-2 to every C_iD_i reproduces all 16 round keys of the example. The results also showed that the shifts add up to 28, so the key schedule returns to C0 and D0 after round 16, and that each C_i and D_i is simply C0 and D0 rotated by the total shift of round i.

The key schedule is a small part of DES, but it explains how 16 different round keys are obtained from one 56-bit key: the rotations move every key bit to different positions, and PC-2 chooses different bits for every round. The security of DES comes from the 16 Feistel rounds and the non-linear S-boxes; its weakness is the short key of 56 bits, which can be found by exhaustive search, and which is why DES was replaced by Triple DES and AES.


## SOURCE CODE

The full source code is available in the GitHub repository https://github.com/lbrty-7/cs-2026-BuligaVladislav, on the branch lab4 (folder lab4).


## REFERENCES

1. Laboratory Work No. 4. Block Ciphers. The DES Algorithm. Cryptography and Security, FCIM, UTM, 2026.

2. National Institute of Standards and Technology. FIPS PUB 46-3. Data Encryption Standard (DES). 1999.

3. Grabbe, J. O. The DES Algorithm Illustrated. Available at: https://page.math.tu-berlin.de/~kant/teaching/hess/krypto-ws2006/des.htm

4. Stallings, W. Cryptography and Network Security: Principles and Practice. 7th ed. Pearson, 2017. Chapter 4 "Block Ciphers and the Data Encryption Standard".
