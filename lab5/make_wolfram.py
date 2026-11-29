from public_key import P, G, E, DEFAULT_MESSAGE, load_values

v = load_values()
r, eg, dh = v["rsa"], v["elgamal"], v["dh"]
W = f'''(* ============================================================
   Laboratory work no. 5 - Public-key cryptography
   Buliga Vladislav, FAF-243
   Run in Wolfram Mathematica or in a Wolfram Cloud notebook
   (wolframcloud.com). Each line ending without ";" prints its value.
   The keys below are the ones used in the report; to generate new
   ones, use the commented lines with RandomPrime / RandomInteger.
   ============================================================ *)

(* ---------- The message as a decimal number ---------- *)
msg = "{DEFAULT_MESSAGE}"
codes = ToCharacterCode[msg]                                  (* ASCII codes *)
hex = StringJoin[IntegerString[codes, 16, 2]]                 (* hexadecimal representation *)
m = FromDigits[hex, 16]                                       (* decimal representation *)

(* ============================================================
   Task 2.1 - RSA, n of at least 2048 bits
   ============================================================ *)
(* p = RandomPrime[{{2^1023, 2^1024 - 1}}]; q = RandomPrime[{{2^1023, 2^1024 - 1}}]; *)
p = {r["p"]};
q = {r["q"]};
PrimeQ[p] && PrimeQ[q]                                        (* both are prime *)
n = p*q
BitLength[n]                                                  (* must be >= 2048 *)
phi = (p - 1)*(q - 1)
e = {E};
GCD[e, phi]                                                   (* must be 1 *)
d = PowerMod[e, -1, phi]                                      (* private exponent *)
Mod[e*d, phi]                                                 (* check: 1 *)
m < n                                                         (* the message fits *)
c = PowerMod[m, e, n]                                         (* encryption *)
mDec = PowerMod[c, d, n]                                      (* decryption *)
FromCharacterCode[IntegerDigits[mDec, 256]]                   (* back to text *)

(* ============================================================
   Task 2.2 - ElGamal with the given p and g = 2
   ============================================================ *)
pE = {P};
g = {G};
BitLength[pE]
(* x = RandomInteger[{{2, pE - 2}}]; *)
x = {eg["x"]};                                                (* private key *)
y = PowerMod[g, x, pE]                                        (* public key *)
(* k = RandomInteger[{{2, pE - 2}}]; repeat until GCD[k, pE - 1] == 1 *)
k = {eg["k"]};
GCD[k, pE - 1]
c1 = PowerMod[g, k, pE]                                       (* first part of the cryptogram *)
c2 = Mod[m*PowerMod[y, k, pE], pE]                            (* second part *)
s = PowerMod[c1, x, pE]                                       (* shared value y^k = c1^x *)
mDecE = Mod[c2*PowerMod[s, -1, pE], pE]                       (* decryption *)
FromCharacterCode[IntegerDigits[mDecE, 256]]

(* ============================================================
   Task 3 - Diffie-Hellman between Alice and Bob, AES-256 key
   ============================================================ *)
(* a = RandomInteger[{{2, pE - 2}}]; b = RandomInteger[{{2, pE - 2}}]; *)
a = {dh["a"]};                                                (* Alice's secret *)
b = {dh["b"]};                                                (* Bob's secret *)
A = PowerMod[g, a, pE]                                        (* Alice -> Bob *)
B = PowerMod[g, b, pE]                                        (* Bob -> Alice *)
KAlice = PowerMod[B, a, pE]
KBob = PowerMod[A, b, pE]
KAlice == KBob                                                (* the same secret *)
aesKey = Hash[ByteArray[IntegerDigits[KAlice, 256, 256]], "SHA256", "HexString"]
StringLength[aesKey]*4                                        (* 256 bits *)
'''
open("lab5.wl", "w").write(W)
print(len(W))
