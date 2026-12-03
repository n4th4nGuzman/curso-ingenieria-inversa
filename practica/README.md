# Práctica: seis crackmes hechos para este curso

Un **crackme** es un programa pensado para practicar ingeniería inversa: pide una contraseña, un serial o un login, y tu trabajo es **entender** cómo valida y obtener la entrada correcta
**sin** el código fuente. Estos seis fueron escritos específicamente para el curso, son **originales**, **inofensivos** (solo leen texto del teclado y lo comparan) y traen su código
fuente en `fuentes/` (**no lo mires antes de intentarlo**: es el equivalente a espiar la respuesta).

> **Hábito correcto:** estos programas son propios del curso e inofensivos, así que los ejercicios de terminal del módulo 02 los ejecutan en tu PC. Pero **cualquier programa desconocido** va **siempre en la máquina virtual** (módulo 00), y desde el módulo 10 (depurador) conviene ejecutar también estos dentro de la VM para practicar la misma disciplina.
> El análisis estático (Ghidra, scripts) se hace en tu PC; la ejecución y el depurador, en la VM.

## Los programas

| Archivo | Tema | Módulos | Dificultad | Qué practica | Tamaño | SHA-256 |
|---|---|---|---|---|---|---|
| `crackme_01.exe` | Contraseña en texto plano | 01–02, 07, 09 | ★☆☆☆☆ | Triage, `strings`, XREF, `strcmp` | 13824 B | `974f8c03b2735ccd8f146d4333822dd703e5bc83e680957da35370cdd1f5f94c` |
| `crackme_02.exe` | Usuario + serial (hash FNV-1a) | 03, 04, 05, 08, 09, 10 | ★★☆☆☆ | Reconocer un hash por su constante; keygen; verificar con el depurador | 14336 B | `fbf2c74a3eb48c53286c05c4c338efdb71088a19d6179a82508137580e9094ef` |
| `crackme_03.exe` | Secreto ofuscado con XOR + `IsDebuggerPresent` | 08, 09, 10, 11 | ★★★☆☆ | Ofuscación de strings; anti-debug; análisis estático vs. dinámico; adjuntarse tarde | 14336 B | `ddace813d271a038e6729b8bd2b8c76571b5c0f0171884f44085780f4c40a295` |
| `crackme_04.exe` | Validación con una VM de pila (bytecode cifrado) | 08, 09, 12 | ★★★★☆ | Tabla de opcodes, desensamblador, extracción de bytecode, resolución por posición | 14848 B | `01e064a28a3a40d3d087f67589beb2df5a5eb6ef77dbd1fa18a08ba60a726b2c` |
| `crackme_05.exe` | Serial de 4 grupos de 16 bits con checksum | 03, 05, 08, 14 | ★★★☆☆ | Tipos `ushort`, rotación de 16 bits, semillas, checksum, `sscanf` | 14848 B | `93a11eeebb48edd9e5768766cba5c2ff1e8a490337012fc3766b2ccddcea5abb` |
| `crackme_06.exe` | Login con clave oculta (RC4) y 3 chequeos anti-debug | 08, 11, 14 | ★★★★☆ | RC4, hash encadenado, anti-debug (API, DR0–DR3, tiempo), análisis estático puro | 15872 B | `7dcadf9246d0b702633a52f64f6105e507bab80ef7797f542ed0582bde448817` |

*(Los hashes corresponden a los archivos entregados con el curso. Si los recompilás, los tuyos serán distintos: es normal.)*

## Orden recomendado

1. `crackme_01` → ejercicio 9.1 (Ghidra).
2. `crackme_02` → ejercicio 9.2 (y el keygen del 8.5); verificación con el depurador en el 10.2.
3. `crackme_03` → ejercicios 9.3, 10.3 y 10.4, y módulo 11.
4. `crackme_04` → primera mirada en el 9.4; se resuelve con el módulo 12 (ejercicio 12.5).
5. `crackme_05` → módulo 14 (tipo B, ejercicio 14.1).
6. `crackme_06` → módulo 14 (tipo C, ejercicio 14.2).

Cada módulo incluye ejercicios guiados con **puntos de control** (direcciones y datos) para comprobar que vas bien sin darte el resultado.

## Cómo trabajar con ellos

1. **Triage** con `herramientas/triage_pe.py` (módulo 07): hash, arquitectura, importaciones, strings.
2. **Ejecutalo en la VM** con entradas falsas y anotá los mensajes exactos.
3. **Ghidra** (módulo 09): string → XREF → función; renombrá lo que entiendas.
4. **Reimplementá** el algoritmo en Python con anchos correctos (`& 0xFFFFFFFF`, 16 bits…) y `assert`.
5. **Verificá** en el programa real (y, si querés, con el depurador: módulo 10).
6. **Anotá todo** en tu bitácora (módulo 13; plantilla en `../plantillas/`).

## Soluciones (spoilers)

La carpeta `soluciones/` contiene los generadores y el script `solucion_crackmes.py`, que calcula la respuesta de cada crackme. Usalo **después** de intentarlo o cuando te
trabes de verdad: mirá primero las **pistas escalonadas** del módulo 14.

```text
PS> python soluciones\solucion_crackmes.py ana
```

## Compilar de nuevo (opcional)

Con MinGW-w64 (gcc) podés recompilar cualquiera. Estos fueron compilados así (sin símbolos, con las rutinas de arranque de MinGW enlazadas dentro del `.exe` por `-static`, sin optimización; la biblioteca de C sigue siendo la que trae Windows):

```text
gcc -O0 -Wall -Wextra -static -s -o crackme_01.exe fuentes\crackme_01.c
```

`crackme_03` y `crackme_06` usan la API de Windows (`windows.h`). Recompilar siempre cambia los hashes, y con otro compilador o versión también pueden cambiar las direcciones: los puntos de control de los módulos corresponden a los archivos entregados.

## El programa de ejemplo `ejemplos\eco.exe`

`ejemplos\eco.exe` **no es un crackme**: lee un nombre, lo saluda y muestra cuántos bytes recibió y cuál fue el primero. Sirve para practicar la terminal (módulo 02) y ver los *bytes invisibles* (BOM, `\r\n`) que a veces llegan por la entrada. Su fuente es `ejemplos\eco.c`:

```text
gcc -O0 -Wall -Wextra -static -s -o eco.exe eco.c
```

> **Si Windows Defender o SmartScreen bloquea o pone en cuarentena un programa de esta carpeta:** son `.exe` sin firma que hacen cosas típicas de los programas de práctica (comprobar depuradores, descifrar textos), así que algunos antivirus desconfían. Restauralo o excluí la carpeta de práctica **dentro de tu máquina virtual**. No desactives la protección de tu PC real.

## Reglas

- Son para **aprender**. No los uses para presentar trabajo ajeno como propio.
- Si trabajás con otras personas, **compartí el método, no solo las respuestas**.
- Si encontrás un error en algún crackme o en sus puntos de control, anotalo: la verificación forma parte del aprendizaje.
