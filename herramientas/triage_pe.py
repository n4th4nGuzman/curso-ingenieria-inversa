"""triage_pe.py - Triage estático de un ejecutable PE (NO lo ejecuta).

Muestra: hash SHA-256, arquitectura, ImageBase, punto de entrada, secciones,
DLLs/funciones importadas y strings legibles. Solo usa la biblioteca estándar.

Uso:  python triage_pe.py programa.exe [--strings-min 6] [--sin-strings]
"""
import argparse
import hashlib
import re
import struct
import sys


def leer_cabeceras(d: bytes):
    if d[:2] != b"MZ":
        raise SystemExit("No es un PE: falta la firma MZ")
    pe = struct.unpack_from("<I", d, 0x3C)[0]
    if d[pe:pe + 4] != b"PE\0\0":
        raise SystemExit("No es un PE: falta la firma PE")
    maquina, nsec = struct.unpack_from("<HH", d, pe + 4)
    tam_opt = struct.unpack_from("<H", d, pe + 20)[0]
    opt = pe + 24
    magic = struct.unpack_from("<H", d, opt)[0]
    es64 = magic == 0x20B
    entry_rva = struct.unpack_from("<I", d, opt + 16)[0]
    if es64:
        image_base = struct.unpack_from("<Q", d, opt + 24)[0]
        dll_char = struct.unpack_from("<H", d, opt + 70)[0]
        dd = opt + 112
    else:
        image_base = struct.unpack_from("<I", d, opt + 28)[0]
        dll_char = struct.unpack_from("<H", d, opt + 70)[0]
        dd = opt + 96
    import_rva = struct.unpack_from("<I", d, dd + 8)[0]
    secs = []
    s = opt + tam_opt
    for i in range(nsec):
        nombre, vsize, vaddr, rsize, roff = struct.unpack_from("<8sIIII", d, s + i * 40)
        secs.append((nombre.rstrip(b"\0").decode(errors="replace"), vaddr, vsize, roff, rsize))
    return dict(maquina=maquina, es64=es64, entry=entry_rva, base=image_base,
                dllchar=dll_char, import_rva=import_rva, secs=secs)


def rva_a_offset(secs, rva):
    for _, va, vs, ro, rs in secs:
        if va <= rva < va + max(vs, rs):
            if rs == 0 or rva - va >= rs:
                return None        # zona sin datos en el archivo (por ejemplo .bss)
            return ro + (rva - va)
    return None


def cstr(d: bytes, off: int) -> str:
    fin = d.index(b"\0", off)
    return d[off:fin].decode("ascii", errors="replace")


def importaciones(d: bytes, h):
    res = {}
    off = rva_a_offset(h["secs"], h["import_rva"]) if h["import_rva"] else None
    if off is None:
        return res
    while True:
        orig, _, _, name_rva, first = struct.unpack_from("<IIIII", d, off)
        if name_rva == 0:
            break
        dll = cstr(d, rva_a_offset(h["secs"], name_rva))
        tabla = rva_a_offset(h["secs"], orig or first)
        paso = 8 if h["es64"] else 4
        fn = []
        while tabla is not None:
            v = int.from_bytes(d[tabla:tabla + paso], "little")
            if v == 0:
                break
            if v >> (paso * 8 - 1):
                fn.append(f"#ordinal {v & 0xFFFF}")
            else:
                fn.append(cstr(d, rva_a_offset(h["secs"], v & 0x7FFFFFFF) + 2))
            tabla += paso
        res[dll] = fn
        off += 20
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("archivo")
    ap.add_argument("--strings-min", type=int, default=6)
    ap.add_argument("--sin-strings", action="store_true")
    a = ap.parse_args()
    with open(a.archivo, "rb") as f:
        d = f.read()
    try:
        h = leer_cabeceras(d)
    except (struct.error, IndexError, ValueError):
        raise SystemExit("El archivo esta truncado o no tiene una estructura PE valida")
    print(f"SHA-256   : {hashlib.sha256(d).hexdigest()}")
    print(f"Tamano    : {len(d)} bytes")
    print(f"Maquina   : {'x86-64' if h['maquina'] == 0x8664 else 'x86' if h['maquina'] == 0x14C else hex(h['maquina'])}"
          f" ({'PE32+' if h['es64'] else 'PE32'})")
    print(f"ImageBase : {h['base']:#x}")
    print(f"Entrada   : RVA {h['entry']:#x} -> VA {h['base'] + h['entry']:#x}")
    print(f"ASLR      : {'si' if h['dllchar'] & 0x40 else 'no'} (DllCharacteristics={h['dllchar']:#x})")
    print("\nSecciones (nombre, RVA, tam. virtual, offset en archivo, tam. en archivo):")
    for n, va, vs, ro, rs in h["secs"]:
        print(f"  {n:<8} {va:#08x} {vs:#08x} {ro:#08x} {rs:#08x}")
    print("\nImportaciones:")
    for dll, fns in importaciones(d, h).items():
        print(f"  {dll} ({len(fns)})")
        for fn in fns:
            print(f"      {fn}")
    if not a.sin_strings:
        print(f"\nStrings (>= {a.strings_min} caracteres) con offset en archivo y VA:")
        for m in re.finditer(rb"[\x20-\x7e]{%d,}" % a.strings_min, d):
            va = ""
            for _, sva, svs, ro, rs in h["secs"]:
                if ro <= m.start() < ro + rs:
                    va = f"{h['base'] + sva + (m.start() - ro):#x}"
                    break
            print(f"  {m.start():#08x}  {va:<12} {m.group().decode()}")


if __name__ == "__main__":
    sys.exit(main())
