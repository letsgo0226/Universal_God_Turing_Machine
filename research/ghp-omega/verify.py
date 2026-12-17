"""Run with python3 verify.py from any directory."""
from pathlib import Path
from subprocess import check_output

root = Path(__file__).resolve().parent


def run(*args, version=13):
    return check_output(["sh", str(root / f"GHP{version}.sh"), *map(str, args)], timeout=5)


def check(ok, label):
    if not ok:
        raise SystemExit(f"Failed: {label}")


for v, size in [(12, 1550), (13, 1898)]:
    data = (root / f"GHP{v}.sh").read_bytes()
    check(data.isascii() and len(data) == size and data.count(b"\n") == 1, v)
    check(run(version=v) == data, "quine")

code = run("self").strip().decode()
check(int(code, 16) == int.from_bytes(b"\x01" + data, "big"), "source integer")
check(run("dec", code) == data, "source recovery")
for s in ["", "000", "中文🐬", "a\nb"]:
    check(run("dec", run("enc", s).strip().decode()) == s.encode() + b"\n", s)
for args in [("seed",), ("ca", 110, 256), ("enum", 1000), ("h", 64), ("h", 32)]:
    check(run(*args) == run(*args, version=12), args)
for n in [0, 63, 64, 72, 90, 126, 255, 4095, 65535]:
    for t in [0, 1, 256]:
        forward = run("tm", n, t, version=12)
        check(run("undo", n, t) == forward + b"0 0 True\n", (n, t))
check(run("tm", 63, 256).startswith(b"256 0 -256 False "), "left walk")
print("PASS: both quines, source recovery, text, regression and 27 rollback cases")
