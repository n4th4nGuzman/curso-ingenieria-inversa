"""Soluciones de los crackmes de práctica (SPOILER: no lo abras antes de intentarlo).

Uso:  python solucion_crackmes.py [usuario]
Imprime las respuestas de los 4 crackmes. Para el 2 usa el usuario dado
(por defecto 'ana'). Para el 4 lee el bytecode cifrado desde el código fuente
../fuentes/crackme_04.c (podrías sacarlo igual del .exe, como en el módulo 12).
"""
import re
import sys
from pathlib import Path

M32 = 0xFFFFFFFF
FUENTES = Path(__file__).resolve().parent.parent / "fuentes"


def rol32(x, n):
    n &= 31
    return ((x << n) | (x >> (32 - n))) & M32


# ---- crackme_01: texto plano -------------------------------------------------
PW1 = "mate-y-facturas"


# ---- crackme_02: FNV-1a + XOR + rotación ------------------------------------
def serial2(user: str) -> str:
    h = 0x811C9DC5
    for b in user.encode("ascii"):
        h ^= b
        h = (h * 0x01000193) & M32
    return f"{rol32(h ^ 0xA5A5A5A5, 7):08X}"


# ---- crackme_03: XOR de un byte ---------------------------------------------
SECRET_ENC = bytes([0x4E, 0x56, 0x1A, 0x54, 0x56, 0x44, 0x5E, 0x1A, 0x44, 0x58,
                    0x44, 0x1A, 0x52, 0x4F, 0x47, 0x52, 0x45, 0x43, 0x58])
PW3 = bytes(b ^ 0x37 for b in SECRET_ENC).decode()


# ---- crackme_04: VM de pila -------------------------------------------------
def leer_bytecode_cifrado() -> bytes:
    fuente = (FUENTES / "crackme_04.c").read_text(encoding="utf-8")
    cuerpo = re.search(r"CODE_ENC\[\]\s*=\s*\{(.*?)\};", fuente, re.S).group(1)
    return bytes(int(x, 16) for x in re.findall(r"0x([0-9A-Fa-f]{2})", cuerpo))


def solve4(code_enc: bytes) -> str:
    code = bytes(b ^ ((0x5C + 3 * i) & 0xFF) for i, b in enumerate(code_enc))
    # cabecera: LEN (1 byte) + CHK 8 (5 bytes); luego, por cada carácter:
    #   PUSHC i, PUSHI k, XOR, PUSHI a, ADD, PUSHI 3, MUL, CHK t   (16 bytes)
    pc = 6
    out = {}
    while code[pc] != 0xFF:
        assert code[pc] == 0x10 and code[pc + 2] == 0x11 and code[pc + 4] == 0x22
        i, k, a = code[pc + 1], code[pc + 3], code[pc + 6]
        t = int.from_bytes(code[pc + 12:pc + 16], "little")
        out[i] = [c for c in range(256) if ((c ^ k) + a) * 3 == t][0]
        pc += 16
    return "".join(chr(out[i]) for i in sorted(out))


# ---- crackme_05: tres mezclas de 16 bits + checksum (suma) ------------------
def rol16(x, n):
    n &= 15
    x &= 0xFFFF
    return ((x << n) | (x >> ((16 - n) & 15))) & 0xFFFF


def mezcla16(user: str, semilla: int) -> int:
    acc = semilla
    for b in user.encode("ascii"):
        acc ^= b
        acc = (acc * 0x4F35) & 0xFFFF
        acc = (acc + 0x1337) & 0xFFFF
        acc = rol16(acc, 5)
    return acc


def serial5(user: str) -> str:
    a, b, c = (mezcla16(user, s) for s in (0xACE1, 0x1D2C, 0x9B3F))
    return "-".join(f"{g:04X}" for g in (a, b, c, (a + b + c) & 0xFFFF))


# ---- crackme_06: RC4 oculta una clave; password = f(usuario, clave) ------------
def rc4(clave: bytes, datos: bytes) -> bytes:
    s = list(range(256))
    j = 0
    for i in range(256):
        j = (j + s[i] + clave[i % len(clave)]) & 0xFF
        s[i], s[j] = s[j], s[i]
    i = j = 0
    salida = bytearray()
    for b in datos:
        i = (i + 1) & 0xFF
        j = (j + s[i]) & 0xFF
        s[i], s[j] = s[j], s[i]
        salida.append(b ^ s[(s[i] + s[j]) & 0xFF])
    return bytes(salida)


CLAVE_CIFRADA6 = bytes.fromhex("715B8267F5E82036")


def password6(user: str) -> str:
    clave = rc4(b"taller-rc4", CLAVE_CIFRADA6)
    c = 0x811C9DC5
    for b in user.encode("ascii"):
        c ^= b
        c = (c * 0x01000193) & M32
    for k in clave:
        c = rol32(((c ^ k) * 0x85EBCA6B) & M32, 13)
    return f"{c:08x}{((c >> 16) ^ (c & 0xFFFF) ^ 0x5A5A) & 0xFFFF:04x}"


if __name__ == "__main__":
    user = sys.argv[1] if len(sys.argv) > 1 else "ana"
    print("crackme_01 password:", PW1)
    print(f"crackme_02 usuario={user} serial={serial2(user)}")
    print("crackme_03 password:", PW3)
    print("crackme_04 password:", solve4(leer_bytecode_cifrado()))
    print(f"crackme_05 usuario={user} serial={serial5(user)}")
    print(f"crackme_06 usuario={user} password={password6(user)}  (el usuario debe tener 5+ caracteres)")
