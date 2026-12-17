# GHP–Ω bounded experiments

Run from this directory with POSIX sh and Python 3.8+ in a UTF-8 environment.
GHP12.sh is the unchanged 1,550-byte baseline. GHP13.sh is an experimental 1,898-byte ASCII one-liner. Keep LF endings.

```sh
python3 verify.py
sh GHP13.sh
sh GHP13.sh dec "$(sh GHP13.sh self)" | cmp - GHP13.sh
sh GHP13.sh undo 63 256
```

No arguments prints the program. The self command encodes a leading byte 1 and the complete source as a hexadecimal integer. Hexadecimal decoding adds no newline. Decimal enc and dec retain the text interface for short UTF-8 inputs. Encoding expands the source.

The undo command logs the previous state, head and symbol per transition. Its first line is the forward result. The final line reports restored state, head and equality of the nonzero tape positions with the seed. This requires history proportional to steps. The transition function itself can lose information.

The seed, ca, h, tm and enum modes are inherited. Runs stop at 256 transitions or earlier. The h mode uses a finite Walsh–Hadamard transform. These experiments do not reconstruct external archives or establish universality or the Hilbert–Pólya conjecture.
