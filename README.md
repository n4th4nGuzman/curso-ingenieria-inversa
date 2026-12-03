# Material de práctica: Ingeniería Inversa desde Cero

Archivos de práctica del libro **Curso de Ciberseguridad: ingeniería inversa de cero a experto**.
Acá están los seis crackmes del libro con su código fuente, el programa de ejemplo del módulo 02,
el script de triage del módulo 07 y la plantilla de bitácora del módulo 13.

## Cómo descargarlo

- **Más fácil:** entrá a [Releases](../../releases/latest) y bajá `curso-ingenieria-inversa-practica.zip`.
- **Con git:** `git clone https://github.com/n4th4nGuzman/curso-ingenieria-inversa.git`

## Qué hay

```text
practica/
├── crackme_01.exe … 06.exe   programas de entrenamiento
├── fuentes/                  código fuente en C (no lo mires antes de intentarlo)
├── ejemplos/eco.exe          ejemplo para practicar la terminal (módulo 02)
├── soluciones/               ¡spoilers!
└── README.md                 cómo usar los crackmes
herramientas/triage_pe.py     inspecciona un .exe sin ejecutarlo (módulo 07)
plantillas/PLANTILLA-BITACORA.md
```

| Archivo | Tema | Dificultad | SHA-256 |
|---|---|---|---|
| `crackme_01.exe` | Contraseña en texto plano | ★☆☆☆☆ | `974f8c03b2735ccd8f146d4333822dd703e5bc83e680957da35370cdd1f5f94c` |
| `crackme_02.exe` | Usuario + serial (hash FNV-1a) | ★★☆☆☆ | `fbf2c74a3eb48c53286c05c4c338efdb71088a19d6179a82508137580e9094ef` |
| `crackme_03.exe` | Secreto con XOR + anti-debug | ★★★☆☆ | `ddace813d271a038e6729b8bd2b8c76571b5c0f0171884f44085780f4c40a295` |
| `crackme_04.exe` | Validación con una VM de bytecode | ★★★★☆ | `01e064a28a3a40d3d087f67589beb2df5a5eb6ef77dbd1fa18a08ba60a726b2c` |
| `crackme_05.exe` | Serial de 4 grupos de 16 bits con checksum | ★★★☆☆ | `93a11eeebb48edd9e5768766cba5c2ff1e8a490337012fc3766b2ccddcea5abb` |
| `crackme_06.exe` | Login con RC4 y 3 chequeos anti-debug | ★★★★☆ | `7dcadf9246d0b702633a52f64f6105e507bab80ef7797f542ed0582bde448817` |

Verificá que el archivo que bajaste es el original:

```text
PS> Get-FileHash .\practica\crackme_01.exe -Algorithm SHA256
```

## Antes de ejecutar

- Los programas son originales, inofensivos (leen texto del teclado y lo comparan) y traen su código fuente.
- Aun así, el hábito correcto es **ejecutarlos dentro de una máquina virtual** (módulo 00 del libro).
- Son `.exe` sin firma y comprueban depuradores, así que Windows Defender o SmartScreen pueden bloquearlos.
  Si pasa, restauralos o excluí la carpeta **dentro de tu VM**. No desactives la protección de tu PC real.
- Si recompilás los programas, los hashes cambian. Es normal.

## Uso responsable

Son para aprender. No los uses para presentar trabajo ajeno como propio. Si hacés un desafío para una
beca o un empleo, la solución tiene que ser tuya.

## Errores

Si encontrás un error en un crackme o en las respuestas del libro, abrí un [issue](../../issues).
