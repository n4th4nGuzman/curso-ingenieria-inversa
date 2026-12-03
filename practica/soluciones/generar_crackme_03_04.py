"""Genera las constantes de crackme_03 y crackme_04 (SPOILER: contiene las respuestas)."""
SECRET = b"ya-casi-sos-experto"
XOR_KEY = 0x37
enc3 = bytes(b ^ XOR_KEY for b in SECRET)
print("crackme_03 secret enc:", ", ".join(f"0x{b:02X}" for b in enc3), "len", len(enc3))

PW = b"cyb3r-RE"
assert len(PW) == 8
code = bytearray()
code += bytes([0x01, 0x30]) + (8).to_bytes(4, "little")          # LEN ; CHK 8
rows = []
for i, c in enumerate(PW):
    k = (0x41 + 17 * i) & 0xFF
    a = (7 * i + 13) & 0xFF
    t = ((c ^ k) + a) * 3
    rows.append((i, k, a, t))
    code += bytes([0x10, i, 0x11, k, 0x22, 0x11, a, 0x20, 0x11, 3, 0x23, 0x30]) + t.to_bytes(4, "little")
code += bytes([0xFF])
enc4 = bytes(b ^ ((0x5C + 3 * i) & 0xFF) for i, b in enumerate(code))
print("crackme_04 code len", len(code))
print("crackme_04 enc:", ", ".join(f"0x{b:02X}" for b in enc4))
print("password:", PW.decode(), rows)


def formatear(datos: bytes, por_linea: int = 16) -> str:
    filas = []
    for i in range(0, len(datos), por_linea):
        filas.append("    " + ", ".join(f"0x{b:02X}" for b in datos[i:i + por_linea]))
    return ",\n".join(filas)


if __name__ == "__main__":
    import re
    from pathlib import Path
    ruta = Path(__file__).resolve().parent.parent / "fuentes" / "crackme_04.c"
    fuente = ruta.read_text(encoding="utf-8")
    nuevo = re.sub(r"(CODE_ENC\[\] = \{\n).*?(\n\};)", lambda m: m.group(1) + formatear(enc4) + m.group(2), fuente, flags=re.S)
    ruta.write_text(nuevo, encoding="utf-8")
    print("crackme_04.c actualizado con el bytecode generado")
