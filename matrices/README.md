# Quaternary Hadamard matrices are now known for every even order up to 1,000

This collection provides **18 explicit matrices**, one for each even order below 1,000 listed as unresolved in the 26 December 2026 version of [Vlad Zaitsev’s catalogue](https://www.cs.uleth.ca/~zaitsevv/quaternary.html).

Together with previously known constructions, these matrices establish the existence of a quaternary Hadamard matrix for every positive even order up to and including 1,000. For order 1,000, [Paley’s construction](https://doi.org/10.1002/sapm1933121311) at the prime 499 gives a real Hadamard matrix of order 500. Its Kronecker product with the order-two Hadamard matrix gives the required matrix.

## The 18 matrices

Each order links to its complete matrix in plain text. The [construction notes](NOTES.md) explain how the matrices were obtained and credit the methods used. The border width counts the rows and columns added to a square core.

| Order | Core order | Border width | Construction notes |
| ---: | ---: | ---: | --- |
| [446](0002-0998/BH446.txt) | 444 | 2 | [Cyclic shift by 111](NOTES.md#order-446) |
| [478](0002-0998/BH478.txt) | 464 | 14 | [Eight layers of size 29](NOTES.md#order-478) |
| [506](0002-0998/BH506.txt) | 504 | 2 | [Reflection on the factor of order 7](NOTES.md#order-506) |
| [574](0002-0998/BH574.txt) | 574 | 0 | [Reflections on factors of orders 7 and 41](NOTES.md#order-574) |
| [598](0002-0998/BH598.txt) | 598 | 0 | [Reflections on factors of orders 13 and 23](NOTES.md#order-598) |
| [606](0002-0998/BH606.txt) | 606 | 0 | [Reflections on factors of orders 3 and 101](NOTES.md#order-606) |
| [622](0002-0998/BH622.txt) | 616 | 6 | [Border indexed by two binary coordinates](NOTES.md#order-622) |
| [658](0002-0998/BH658.txt) | 648 | 10 | [Two ternary planes](NOTES.md#order-658) |
| [682](0002-0998/BH682.txt) | 682 | 0 | [Reflections on factors of orders 11 and 31](NOTES.md#order-682) |
| [694](0002-0998/BH694.txt) | 684 | 10 | [Corner from a three-by-three grid](NOTES.md#order-694) |
| [718](0002-0998/BH718.txt) | 704 | 14 | [Eight parity classes](NOTES.md#order-718) |
| [826](0002-0998/BH826.txt) | 816 | 10 | [Translation and a Paley conference matrix](NOTES.md#order-826) |
| [838](0002-0998/BH838.txt) | 832 | 6 | [A reflection mixing two coordinates modulo 4](NOTES.md#order-838) |
| [886](0002-0998/BH886.txt) | 876 | 10 | [Layer exchange and reversal](NOTES.md#order-886) |
| [958](0002-0998/BH958.txt) | 952 | 6 | [Multiplier 4 modulo 17](NOTES.md#order-958) |
| [974](0002-0998/BH974.txt) | 972 | 2 | [Multiplicative orbits in the field of order 243](NOTES.md#order-974) |
| [982](0002-0998/BH982.txt) | 980 | 2 | [Lines in the plane over the field of order 7](NOTES.md#order-982) |
| [986](0002-0998/BH986.txt) | 986 | 0 | [Multiplier 16 modulo 29](NOTES.md#order-986) |

## Reading a file

A quaternary Hadamard matrix $H$ of order $n$, also denoted $BH(n,4)$, has entries in $\lbrace 1,i,-1,-i\rbrace$ and satisfies $HH^{\ast}=nI_n$, where $H^{\ast}$ is the conjugate transpose.

A file of order $n$ contains $n$ lines of $n$ digits each, without spaces or a header. Each digit $k$ represents $i^k$. Read each line as a string to preserve leading zeros.

| Digit | `0` | `1` | `2` | `3` |
| --- | --- | --- | --- | --- |
| Entry | $1$ | $i$ | $-1$ | $-i$ |

## Verifying the matrices

Run [verify.py](verify.py) from this directory with Python 3.10 or later. It uses only the standard library.

```sh
python3 verify.py
```

To check just one order, give its number.

```sh
python3 verify.py 718
```

The script checks the dimensions, the alphabet and all **4,989,664 unordered pairs of distinct rows** across the 18 files using exact integer arithmetic. A failure gives a nonzero exit status. Each file can be checked directly, independently of the construction notes or any conjecture.

[SHA256SUMS](SHA256SUMS) records the SHA-256 checksums of the original text files with LF line endings. The mathematical check also accepts CRLF line endings.

## Attribution

OpenAI’s ChatGPT and Anthropic’s Claude were used extensively in the searches, construction of the matrices and preparation of these notes. All matrices have been independently verified by exact integer arithmetic. The [references](NOTES.md#references) identify the sources of the methods and the catalogue used to select the orders.

If you use one of these matrices, a reference to this collection, the order and the relevant construction sources would be appreciated. Questions, corrections and pointers to earlier or independent constructions are welcome through GitHub Issues.
