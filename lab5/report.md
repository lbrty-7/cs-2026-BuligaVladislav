# Report on laboratory work no. 5

**Course:** Cryptography and Security  
**Topic:** Public-Key Cryptography. RSA, ElGamal and the Diffie-Hellman Key Exchange  
**Done by:** st. gr. FAF-243, Buliga Vladislav  
**Checked by:** Zaica Maia, asist. univ.  
Chișinău, 2026

---


## 1 AIM OF THE WORK


### 1.1 Purpose of the laboratory work

The purpose of this laboratory work is to study public-key (asymmetric) cryptography and to apply its three classic algorithms with numbers of realistic size: the RSA cipher with a modulus of 2048 bits, the ElGamal cipher and the Diffie-Hellman key exchange over a 2048-bit prime. All the previous laboratory works used symmetric ciphers, in which the sender and the receiver share the same secret key. Public-key cryptography solves the problem these ciphers leave open: how two parties who have never met can communicate securely without first exchanging a secret.


### 1.2 Problem statement

**Tasks of the laboratory work:**

- study the teaching materials on public-key cryptography;
- task 2.1: generate the keys and encrypt and decrypt the message m = Nume Prenume with the RSA algorithm, with n of at least 2048 bits;
- task 2.2: generate the keys and encrypt and decrypt the same message with the ElGamal algorithm, using the given prime p of 2048 bits and the generator g = 2;
- task 3: perform the Diffie-Hellman key exchange between Alice and Bob, who use the AES algorithm with a 256-bit key, with the secret numbers a and b chosen randomly according to the requirements of the algorithm and the same p and g;
- represent the message as a decimal number obtained through the hexadecimal ASCII codes of its characters;
- comment in detail every step of the algorithms.

The message is the name of the author, m = "Buliga Vladislav". The laboratory work recommends Wolfram Alpha or Wolfram Mathematica. Since 2048-bit numbers have more than 600 decimal digits, which does not fit in the input of Wolfram Alpha, the computations were written as a Wolfram Language notebook (lab5.wl), to be run in Mathematica or in a Wolfram Cloud notebook, and as a Python 3 program (public_key.py) that performs the same steps with the same functions and prints every intermediate value. The keys of the report are stored in values_lab5.json and are the same in both.


## 2 THEORETICAL BACKGROUND


### 2.1 Public-Key Cryptography

In a symmetric cipher such as Caesar, Vigenère or DES, the same key encrypts and decrypts, so it must be exchanged in advance over a secure channel. In 1976 Whitfield Diffie and Martin Hellman proposed a different idea: every user has a pair of keys, a public key, which is published, and a private key, which is kept secret. What is encrypted with the public key can be decrypted only with the private key, and the public key cannot be used to compute the private one in a reasonable time.

Public-key algorithms are built on one-way functions: functions that are easy to compute but very hard to invert. RSA uses the multiplication of two large primes, which is easy, while factoring their product is hard. ElGamal and Diffie-Hellman use modular exponentiation g^x mod p, which is easy, while finding x from the result (the discrete logarithm problem) is hard. Public-key algorithms are much slower than symmetric ones, so in practice they are used to exchange or protect a symmetric key, for example an AES key, which then encrypts the data. Task 3 of this work is exactly this situation.


### 2.2 Modular Arithmetic

All three algorithms work with integers modulo a number n, that is, with the remainders 0, 1, ..., n − 1 of the division by n.

- Modular exponentiation a^b mod n is computed by repeated squaring, with about log2(b) multiplications, so it is fast even for 2048-bit numbers. In Wolfram it is PowerMod[a, b, n], in Python pow(a, b, n).
- The greatest common divisor gcd(a, n) is computed with the Euclidean algorithm. If gcd(a, n) = 1, the numbers are coprime and a has a modular inverse a^(−1), the number for which a · a^(−1) ≡ 1 (mod n); it is found with the extended Euclidean algorithm (PowerMod[a, −1, n], pow(a, −1, n)).
- Euler's function φ(n) is the number of integers from 1 to n coprime with n. For a prime p, φ(p) = p − 1, and for n = p · q with distinct primes, φ(n) = (p − 1)(q − 1).
- Euler's theorem: if gcd(a, n) = 1, then a^φ(n) ≡ 1 (mod n). For a prime p this is Fermat's little theorem, a^(p−1) ≡ 1 (mod p). Both RSA and ElGamal decrypt correctly because of these theorems.


### 2.3 The RSA Algorithm

RSA was published in 1977 by Ron Rivest, Adi Shamir and Leonard Adleman.

**Key generation.**

- Choose two large random primes p and q; for n of 2048 bits, each has 1024 bits.
- Compute n = p · q and φ(n) = (p − 1)(q − 1).
- Choose the public exponent e with 1 < e < φ(n) and gcd(e, φ(n)) = 1; the usual value is e = 65537 = 2^16 + 1.
- Compute the private exponent d = e^(−1) mod φ(n), so that e · d ≡ 1 (mod φ(n)).
- The public key is (e, n); the private key is (d, n). The numbers p, q and φ(n) are kept secret or destroyed.

**Encryption and decryption.** A message 0 ≤ m < n is encrypted as c = m^e mod n and decrypted as m = c^d mod n. Decryption works because e · d = 1 + t · φ(n) for some integer t, so c^d = m^(e·d) = m · (m^φ(n))^t ≡ m (mod n) by Euler's theorem.

**Security.** Anyone who can factor n finds p and q, then φ(n) and d. For a modulus of 2048 bits no factoring method known today is fast enough, which is why the laboratory work asks for at least 2048 bits. The value e = 65537 is prime and has only two bits set to 1, so encryption is fast, while it is large enough to avoid the attacks on very small exponents.


### 2.4 The ElGamal Algorithm

ElGamal was published by Taher ElGamal in 1985. It works modulo a large prime p with a generator g, both public.

**Key generation.** The receiver chooses a random private key x with 1 < x < p − 1 and publishes y = g^x mod p.

**Encryption.** For a message 0 ≤ m < p, the sender chooses a new random number k with 1 < k < p − 1, gcd(k, p − 1) = 1, and computes c1 = g^k mod p and c2 = m · y^k mod p. The cryptogram is the pair (c1, c2).

**Decryption.** The receiver computes s = c1^x mod p, which is equal to y^k, because c1^x = g^(k·x) = (g^x)^k = y^k (mod p), and then m = c2 · s^(−1) mod p. Since s^(p−1) ≡ 1, the inverse can also be computed as s^(−1) = c1^(p−1−x) mod p.

**Properties.** ElGamal is a randomized cipher: the same message encrypted twice, with different values of k, gives different cryptograms, and the cryptogram is twice as long as the message. The value k must be secret and new for every message; if it is reused, the ratio of two c2 values reveals the ratio of the messages. The security rests on the difficulty of the discrete logarithm problem: from y = g^x mod p it is infeasible to find x.


### 2.5 The Diffie-Hellman Key Exchange

The Diffie-Hellman protocol (1976) lets two parties, Alice and Bob, agree on a common secret over a public channel. The prime p and the generator g are public.

- Alice chooses a secret a and Bob chooses a secret b, randomly, with 1 < a, b < p − 1.
- Alice sends A = g^a mod p to Bob, and Bob sends B = g^b mod p to Alice.
- Alice computes K = B^a mod p and Bob computes K = A^b mod p. Both obtain the same value, K = g^(a·b) mod p.

An eavesdropper sees p, g, A and B, but to compute K she would need a or b, that is, a discrete logarithm. The protocol by itself does not authenticate the parties: an active attacker in the middle can exchange keys separately with Alice and with Bob (the man-in-the-middle attack), which is why in practice the values A and B are signed or certified.

The shared value K has 2048 bits, while AES-256 needs a key of exactly 256 bits. The key is obtained from K with a key derivation function; in this work the AES-256 key is the SHA-256 hash of K written as 256 bytes in big-endian order. A hash is used instead of simply taking 256 bits of K because it spreads the information of the whole K uniformly over the key.


### 2.6 The Given Prime and Generator

The prime p given in the laboratory work has 2048 bits and is the 2048-bit group of RFC 3526 (group 14), used in IPsec and SSH. It is a safe prime: q = (p − 1)/2 is also prime, which was checked by the program. Because of this, g = 2 generates a subgroup of large prime order q, and there are no small subgroups that would make the discrete logarithm easy.


## 3 IMPLEMENTATION

*Listing 3.1 – Structure of the project*

```
lab5/
├── public_key.py        RSA, ElGamal, Diffie-Hellman, message conversion, menu
├── test_public_key.py   tests (textbook RSA example, round trips, safe prime)
├── values_lab5.json     the keys and secret numbers used in the report
├── lab5.wl              the same steps in the Wolfram Language, with the same values
├── make_wolfram.py      writes lab5.wl from values_lab5.json
├── screenshots/         results of the program
└── report.md            this report
```

*Listing 3.2 – Running the program and the tests*

```
python3 public_key.py
python3 test_public_key.py
```

The Python program uses only the standard library. Python integers have unlimited size, and the built-in pow(a, b, n) computes modular exponentiation and, with b = −1, the modular inverse; these are the same operations as PowerMod in Wolfram.


### 3.1 The Message as a Number

*Listing 3.3 – Converting the message*

```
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
```

As the laboratory work requires, every character is replaced by its ASCII code written as two hexadecimal digits, the digits are joined, and the resulting hexadecimal number is converted to decimal. The reverse function writes the decrypted number in hexadecimal, adds a leading zero if the number of digits is odd, and turns every pair of digits back into a character. Only printable ASCII characters are accepted, because letters with diacritics are not ASCII.


### 3.2 Prime Numbers

*Listing 3.4 – Generating a random prime*

```
def random_prime(bits):
    while True:
        candidate = secrets.randbits(bits) | (0b11 << (bits - 2)) | 1
        if is_probable_prime(candidate):
            return candidate
```

random_prime takes a random odd number of the given size, with its two highest bits set to 1, so that the product of two 1024-bit primes has exactly 2048 bits, and tests it with the Miller–Rabin test (is_probable_prime, 40 rounds), repeating until a prime is found. This is what RandomPrime[{2^1023, 2^1024 − 1}] does in Wolfram. The module secrets is used instead of random because it is a cryptographically secure source of random numbers.


### 3.3 RSA

*Listing 3.5 – RSA key generation, encryption and decryption*

```
def rsa_keys():
    while True:
        p, q = random_prime(1024), random_prime(1024)
        n, phi = p * q, (p - 1) * (q - 1)
        if p != q and n.bit_length() >= 2048 and math.gcd(E, phi) == 1:
            return {"p": p, "q": q, "n": n, "phi": phi, "e": E, "d": pow(E, -1, phi)}


def rsa_run(m, keys):
    c = pow(m, keys["e"], keys["n"])
    m2 = pow(c, keys["d"], keys["n"])
    return {"c": c, "m2": m2}
```

rsa_keys follows the key generation of section 2.3 and repeats it in the unlikely case that p = q, that n has fewer than 2048 bits or that e is not coprime with φ(n). rsa_run encrypts with the public key and decrypts with the private key.


### 3.4 ElGamal and Diffie-Hellman

*Listing 3.6 – ElGamal and Diffie-Hellman*

```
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
```

The private key x of ElGamal and the secrets a and b of Diffie-Hellman are random integers between 2 and p − 2, and k is chosen in the same interval until gcd(k, p − 1) = 1. elgamal_run decrypts in both ways described in section 2.4 and the program checks that the results are equal. dh_run computes the values sent by Alice and Bob, the key of each party, and the AES-256 key as the SHA-256 hash of the 256 bytes of K.


### 3.5 The Wolfram Language Version

The same steps written in the Wolfram Language are in the file lab5.wl, which contains the values of the report and, in comments, the commands that generate new ones. The listing below shows the commands without the long numbers.

*Listing 3.7 – The computations in the Wolfram Language*

```
msg = "Buliga Vladislav"
hex = StringJoin[IntegerString[ToCharacterCode[msg], 16, 2]]
m = FromDigits[hex, 16]

p = RandomPrime[{2^1023, 2^1024 - 1}]; q = RandomPrime[{2^1023, 2^1024 - 1}];
n = p*q; BitLength[n]
phi = (p - 1)*(q - 1); e = 65537; GCD[e, phi]
d = PowerMod[e, -1, phi]
c = PowerMod[m, e, n]
mDec = PowerMod[c, d, n]
FromCharacterCode[IntegerDigits[mDec, 256]]

x = RandomInteger[{2, pE - 2}]; y = PowerMod[g, x, pE]
k = RandomInteger[{2, pE - 2}]; GCD[k, pE - 1]
c1 = PowerMod[g, k, pE]; c2 = Mod[m*PowerMod[y, k, pE], pE]
s = PowerMod[c1, x, pE]; mDecE = Mod[c2*PowerMod[s, -1, pE], pE]

a = RandomInteger[{2, pE - 2}]; b = RandomInteger[{2, pE - 2}];
A = PowerMod[g, a, pE]; B = PowerMod[g, b, pE]
PowerMod[B, a, pE] == PowerMod[A, b, pE]
aesKey = Hash[ByteArray[IntegerDigits[PowerMod[B, a, pE], 256, 256]], "SHA256", "HexString"]
```


## 4 RESULTS


### 4.1 The Message

*Table 4.1 – The message m = "Buliga Vladislav" in ASCII*

| Character | B | u | l | i | g | a | space | V |
|---|---|---|---|---|---|---|---|---|
| ASCII (hex) | 42 | 75 | 6C | 69 | 67 | 61 | 20 | 56 |
| ASCII (dec) | 66 | 117 | 108 | 105 | 103 | 97 | 32 | 86 |

| Character | l | a | d | i | s | l | a | v |
|---|---|---|---|---|---|---|---|---|
| ASCII (hex) | 6C | 61 | 64 | 69 | 73 | 6C | 61 | 76 |
| ASCII (dec) | 108 | 97 | 100 | 105 | 115 | 108 | 97 | 118 |

Joining the hexadecimal codes gives 42756C69676120566C616469736C6176, and converting this number to decimal gives

m = 88338745305441655348408804583450370422 (127 bits).

The message has 16 characters, that is 128 bits, so it is much smaller than n and than p, as both ciphers require.


### 4.2 Task 2.1: RSA

**Step 1. The primes p and q** (1024 bits each, generated randomly and checked with the Miller–Rabin test):

*Listing 4.1 – The prime p*

```
143011955951061126532770503056203397307380381902490133666777618638575315
230429991836828855882238147098422310648789900056921070493410318685158232
864066351804644462441770530697757197180361686997313099914431789084447892
051008193130738450164683365158803669784960568825821099184279081710040815
918282627815577535091
```

*Listing 4.2 – The prime q*

```
142347280513362535126975687786973461735822517359897981190953201533384579
705372589537148249403010623069283640982791941537331087907146228288526448
329414255789446910953265817632442420939945861696015035909327261010476639
787240551776112894056319576059472849704006285288576132368841322615426279
997949903636537605799
```

**Step 2. The modulus n = p · q**, which has 2048 bits:

*Listing 4.3 – The modulus n*

```
203573630105303447361798292997474057205327462559326626898778171063904786
389700411405271363894255900553705677430691873042439090554808269591915992
636386746695370926214516574029185064339172243675539459339335524250501256
407347142976766728030857098238334735640347450250435158247633997585870819
764218595101261951426067544576053433928559259760387412650779636447372856
321322132948859070764249513477976758377082839180562446066729988894405061
023689465402412858705179686415783549167254068183194802220201190886711928
943642463858696132069676309595633933841176928326787519416064138920231088
98587287017378870963584471676275047592709
```

**Step 3. Euler's function φ(n) = (p − 1)(q − 1):**

*Listing 4.4 – φ(n)*

```
203573630105303447361798292997474057205327462559326626898778171063904786
389700411405271363894255900553705677430691873042439090554808269591915992
636386746695370926214516574029185064339172243675539459339335524250501256
407347142976766728030857098238334735640347450250435158247633997585870819
764218595101261951423213952211409197311961797851955644060347607454748975
172744824747139471814891487664236987324230351478885386550414170478462539
439683899932676011893244880339842635433303704699892806038998115399778647
585404873357746886751293822146565420398966898914604754221174470379087116
67034166613053403867668239144822932451820
```

**Step 4. The public exponent** e = 65537. The program checked that gcd(e, φ(n)) = 1, so e has an inverse modulo φ(n).

**Step 5. The private exponent d = e^(−1) mod φ(n)**; the check (e · d) mod φ(n) = 1 confirms it:

*Listing 4.5 – The private exponent d*

```
450156254861537384861556199111859565897066632193991405925979714521279302
433669280266901537384310620080916532237604196733299861196008581858499254
663246217115418078749526861289187779789017525267546247882211638835812473
542468345517692818197839551348085354669868204072402812659217219740671669
442155710546330805503031355638454931938439412007040479991845450239440643
942111784218921407074081425642022433175572005681066729006302113092433147
925583880529218725965012863860872403787087795979499602532487097116680983
384605249660568515922265296023319052202851564623106351858226715402555883
6667213063710116862997209540973403376593
```

The public key is (e, n) and the private key is (d, n).

**Step 6. Encryption c = m^e mod n:**

*Listing 4.6 – The RSA cryptogram c*

```
305998229075395411353450107545298512248496326534306283966333678703060507
042793825046808162601350939223555186772826731821550949257829603874040442
959269919476251459950526059928749906724631857909792020312021884518967202
952551826753503008424392493258813621953696868008149353586504485473171668
617994703980756688995685942982714980184502834554052702561506366879124023
297355454947096334166524868751432822342999917295270176098236974508657926
308030518431773486842114068685629080149089814755110445718203228165519161
883471408277988491548703796827461758933328342522278693976556807729476667
1990760103211792198795365977318253135007
```

**Step 7. Decryption m = c^d mod n** gives back 88338745305441655348408804583450370422, which in hexadecimal is 42756C69676120566C616469736C6176, that is, the text "Buliga Vladislav". Although the message has only 128 bits, the cryptogram has the size of n: the result of the exponentiation is spread over the whole range from 0 to n − 1.

![Figure 4.1 – RSA in the program](screenshots/fig1_rsa.png)

*Figure 4.1 – RSA in the program*


### 4.3 Task 2.2: ElGamal

The public parameters are the given prime p of 2048 bits and g = 2.

**Step 1. The private key** x, a random integer with 1 < x < p − 1:

*Listing 4.7 – The private key x*

```
951297763881987972052941679859533642122143678428365226536900623899222634
752389695649960626369563376921134950324269289632710385595063250856473665
471640506947459209301652681686910086712535297613780676321507099452016261
480853196507996579729532375028875250299279281224993291848422321991223293
154187450617513511501555821544881705328017886801314749582911942118081530
794840502806401060946921222401260825559442186541218378824086615297684256
689075127472116383705530533024378646928073672414197260846791298048097545
979363210634285978962154202728016143142767051757969818053512780168729195
3873612824035437795303158168717317821822
```

**Step 2. The public key y = g^x mod p:**

*Listing 4.8 – The public key y*

```
290419636237774134735316558717533978335925146354480780988088433065266612
714961938853278510169736108160205498524763305569597895381439571702910306
346608276853484399313864335695780392918098909288059004033144515013689795
159897267956200067820701288090884371591455787142907993182253629586209565
022262998262449922415726249656704152471858469144220279291800376934192771
674421694739221769550857379127346375837389815986068020179133127517764414
211996948367330319847244929852303323844074217974171498877456281309655665
884102424843616327458641180061967237123664884115832543645581625804984160
8393150370259485250627798097147491177439
```

**Step 3. The random number k** for this encryption, with 1 < k < p − 1 and gcd(k, p − 1) = 1:

*Listing 4.9 – The random number k*

```
242183771217608185836380747364713726520230134804549653671687197944499880
525726778990092684018644717038946376633206746389662600136967552553420920
825502817534101115615464522398224557272804110566241567797104500591848604
738635800748803797214144495691234681370311612072511786333434862471656447
178690667934989179151836849591823386522690656982291435939014514336158457
164449494619391789866541094810464517559847952332547712713619601265314371
080941098156571973559911793237733331894663815753848004978354161491887617
714381499584133194135929784084447179009348557950634471207139183786126345
21439900632800761318220091586569399837999
```

**Step 4. The first part of the cryptogram, c1 = g^k mod p:**

*Listing 4.10 – c1*

```
157872722799079624638261239664730721815181570929523349643580565277856445
086358046233869104839441064916321567043988711506941481535866270477817551
932864706811844296641432755591881819033957054818461237993425358906619809
647698076577186902360707523438304346913229303696120375481172115233769672
056929050438263386982197727542315447666458058138818114958997237902934955
330482744596860280259085860906825767904375688811442460765626384052328188
326183065434672588082723321091220227917229331873357131047976742930260849
977165888304962442474066570681113839738112953312191247572081671171697241
28120623121397094307361428040171454887695
```

**Step 5. The second part, c2 = m · y^k mod p:**

*Listing 4.11 – c2*

```
222453208811205782805023770030706872836015961066917896724764004506076007
797532283295251745292476944484514360978093909359810081761157035974801473
469390906755985728030323874852839067845345646207144936376761454672452858
533332456580789087103887468839883843307473177347205047816356266551405106
924034065633486379190101577176240440187870311887295967243421021501775562
305223042500508453810208792182850254074020005049898093550876238628548966
418423736482287049945165453648419513495788572244045181114618687975578925
088254790946570943670739645349226894172050616917849323661083043388824117
48866881728427017635348404310525806693602
```

The cryptogram is the pair (c1, c2), together 4096 bits for a message of 128 bits.

**Step 6. The receiver computes s = c1^x mod p**, which is equal to y^k mod p, the value the sender used:

*Listing 4.12 – s = c1^x mod p*

```
181864188820457394196889036365858806092101335837060909531754572570745111
695086684952291685072830787284084305902487733727277185125665440977025172
513140199496867887969865741579235781531760679971399392271375705123387647
909676280337379291010136186664743370770604321802127511440751019246628271
490229437307993809229296200544915195149968670154886902592024318837249716
722032663089289252909953463551413083093149392455661170586071123857409098
438557618642804027735209042368988694726964671296383983898320698625251817
695068743665637971545368350864746967817611118082304911939436857061166699
59431578944559526720560652789104533551580
```

**Step 7. Decryption m = c2 · s^(−1) mod p** gives back 88338745305441655348408804583450370422, that is, "Buliga Vladislav". The program also computed m = c2 · c1^(p−1−x) mod p and obtained the same result.

![Figure 4.2 – ElGamal in the program](screenshots/fig2_elgamal.png)

*Figure 4.2 – ElGamal in the program*


### 4.4 Task 3: Diffie-Hellman for AES-256

The public parameters are the same p and g = 2.

**Step 1. The secret numbers** of Alice and Bob, chosen randomly with 1 < a, b < p − 1:

*Listing 4.13 – Alice's secret a*

```
281192005072560890053521803924945323324966676383506107645536953967506788
066201836996176534654187130735600550509827953572004101728505857869388185
102771511662904775251572425442439470460588971474556568929216629871365708
826467756976141348112988592393302691922530420730457199291745842828662362
975846160675184566963002964866636586087000774661552449942659132334416755
876019860137383316477634851461886131943201075955982454089528248497973264
959463388389156545990042438340992694702894480677965150025688342616953945
527594803029140733792743398250217916488819244916781888065187076756265175
3858814136604607534108249910151450610860
```

*Listing 4.14 – Bob's secret b*

```
154670615401555882528557903956144616870620301774150697180254885151171723
747405477431719613098999565221934869043428300582451865902637532695048727
152781008797860321508064038483770308035760205821733840350633245978296979
314054735519025731628397710899155558408587331852055087035323805731582232
692171165536943697149692841294941905685875427203978744436211839731033059
200475665073797444378067565657780911102634346731453410751701755111818446
113075731109921089866678001989591560528626664045213931995570006538385033
303374198506246450808761188190594530318770173262565121926538725309575326
27163400293874886014289671583353983968276
```

**Step 2. Alice sends A = g^a mod p to Bob:**

*Listing 4.15 – A*

```
713532502424494657398948356792111604203349120060620372978983043075085001
903335574584473376101839452991992004647450428727977772204959528803319348
318683591136101376130498932579457625094745546825897200270772308222744648
953606191679435264024855446597231680822783307555149044309457842925254714
643875115998761607307639261676167619919923223452739509254960034587531967
099880756041674963402939572626182780542796130568543143708270391259740374
908349964138857499665662791522024592178062461983002251250647715667284533
930247123094806566419111215913683134107760734199674698146582670624974078
2731485188625765043421942421098016184101
```

**Step 3. Bob sends B = g^b mod p to Alice:**

*Listing 4.16 – B*

```
293198432936065393221846010636979587125507792833141696149200197294629826
968187765109419421705200585979726383905713645424659247624913744314860703
379159890351531209602720056029937597570719010066322107612379843941890888
516109310692457951024639715134979112530626012085525795902025954350206336
961819176129476570979304681245720447419341087910976175631420874336849310
722460944578688189329262152334925608484732125341492590176884143765142019
053105325854189360391920616114097949469847342578911663236108425448014248
379082295181376942944144398522130809637682932538946981966065233372909521
22881584633019821053717320847341407379464
```

**Steps 4 and 5. Alice computes K = B^a mod p and Bob computes K = A^b mod p.** Both obtain the same number, g^(a·b) mod p:

*Listing 4.17 – The common secret K*

```
222252114782015232300597983800099355849505549250249780555426276315208093
395068313131412297548409762057154686748640095892312462170658055303208624
854710302242968630893717050393170956886950248971892083436993685787198610
017737553971794072835759549611421578656325434636981281127296677816246316
076366301953903630869006568422561183197937088574338007307144224388597407
155236897709699157763794040587626235851038782579673119644794452175190628
329283421253139220778530406399711537873705249843972569739518642592259253
328981591698916849834017770323706328385937521600718601186785065754850201
74655833696529041892184457900766218607852
```

**Step 6. The AES-256 key** is the SHA-256 hash of K written on 256 bytes:

AES-256 key = 04C3C7EE738FA84DBC228744D7B78A61927125BC13C07D0C59E62A22605ECB4C (64 hexadecimal digits = 256 bits).

Alice and Bob can now encrypt their messages with AES-256 using this key, without having sent it over the channel. An eavesdropper knows only p, g, A and B.

![Figure 4.3 – The Diffie-Hellman exchange in the program](screenshots/fig3_dh.png)

*Figure 4.3 – The Diffie-Hellman exchange in the program*


### 4.5 Verification

*Listing 4.18 – Running the tests*

```
test_message_conversion: passed
test_given_p_is_a_2048_bit_safe_prime: passed
test_textbook_rsa_example: passed
test_rsa_with_the_report_keys: passed
test_elgamal_with_the_report_keys: passed
test_diffie_hellman_gives_the_same_256_bit_key: passed
```

The tests check the conversion of the message, the textbook RSA example (p = 61, q = 53, e = 17 gives d = 2753, and m = 65 is encrypted as c = 2790), that the given p and (p − 1)/2 are prime, and that all the keys of the report satisfy the conditions of the algorithms and decrypt the message correctly. The program also rejects invalid input (figure 4.4): a menu choice that does not exist and messages with characters that are not ASCII.

![Figure 4.4 – Invalid input](screenshots/fig4_invalid.png)

*Figure 4.4 – Invalid input*

*Table 4.2 – Comparison of the three algorithms*

| Algorithm | Purpose | Public / private values | Hard problem | Size of the result |
|---|---|---|---|---|
| RSA | encryption, signatures | (e, n) / d | factoring n | the size of n (2048 bits) |
| ElGamal | encryption, signatures | (p, g, y) / x | discrete logarithm | two numbers modulo p (4096 bits) |
| Diffie-Hellman | key agreement | (p, g, A, B) / a, b | discrete logarithm | common secret K (2048 bits), AES key 256 bits |


## CONCLUSION

In this laboratory work I applied the three classic public-key algorithms with numbers of 2048 bits to the message "Buliga Vladislav", represented through its hexadecimal ASCII codes as the decimal number 88338745305441655348408804583450370422. With RSA I generated two primes of 1024 bits, the modulus n of 2048 bits, the public exponent e = 65537 and the private exponent d, and the message was decrypted correctly. With ElGamal I used the given prime p and the generator g = 2, generated the private key x and the public key y, and encrypted the message into the pair (c1, c2), which was decrypted back to the original. With Diffie-Hellman, Alice and Bob exchanged only A and B and still obtained the same 2048-bit secret, from which the 256-bit AES key was derived with SHA-256.

The work showed the main ideas of public-key cryptography: a key can be made public because computing the private key from it requires factoring a 2048-bit number or solving a discrete logarithm, and both are infeasible today. It also showed the practical differences between the algorithms. RSA is deterministic and its cryptogram has the size of n; ElGamal is randomized and its cryptogram is twice as long; Diffie-Hellman does not encrypt at all, but creates a common key for a fast symmetric cipher such as AES. This combination, a public-key algorithm to agree on a key and a symmetric cipher to encrypt the data, is the way secure connections such as TLS work.


## SOURCE CODE

The full source code is available in the GitHub repository https://github.com/lbrty-7/cs-2026-BuligaVladislav, on the branch lab5 (folder lab5).


## REFERENCES

1. Laboratory Work No. 5. Public-Key Cryptography. Cryptography and Security, FCIM, UTM, 2026.

2. Rivest, R., Shamir, A., Adleman, L. A Method for Obtaining Digital Signatures and Public-Key Cryptosystems. Communications of the ACM, 21(2), 1978.

3. ElGamal, T. A Public Key Cryptosystem and a Signature Scheme Based on Discrete Logarithms. IEEE Transactions on Information Theory, 31(4), 1985.

4. Diffie, W., Hellman, M. New Directions in Cryptography. IEEE Transactions on Information Theory, 22(6), 1976.

5. Kivinen, T., Kojo, M. RFC 3526. More Modular Exponential (MODP) Diffie-Hellman Groups for Internet Key Exchange (IKE). IETF, 2003.

6. Stallings, W. Cryptography and Network Security: Principles and Practice. 7th ed. Pearson, 2017. Chapters 9 and 10.
