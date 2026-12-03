/* crackme_06: login con clave oculta (RC4) y varios chequeos anti-debug.
 * Objetivo didáctico: reconocer RC4, extraer una clave cifrada, reproducir un hash
 * encadenado y razonar sobre IsDebuggerPresent + registros DR0-DR3 + tiempo. */
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <windows.h>

static const unsigned char CLAVE_CIFRADA[8] = {0x71, 0x5B, 0x82, 0x67, 0xF5, 0xE8, 0x20, 0x36};

static void rc4(const unsigned char *clave, size_t lc, unsigned char *datos, size_t n)
{
    unsigned char s[256], t;
    unsigned int i, j = 0;
    size_t k;

    for (i = 0; i < 256; i++)
        s[i] = (unsigned char)i;
    for (i = 0; i < 256; i++) {
        j = (j + s[i] + clave[i % lc]) & 0xFF;
        t = s[i]; s[i] = s[j]; s[j] = t;
    }
    i = j = 0;
    for (k = 0; k < n; k++) {
        i = (i + 1) & 0xFF;
        j = (j + s[i]) & 0xFF;
        t = s[i]; s[i] = s[j]; s[j] = t;
        datos[k] ^= s[(s[i] + s[j]) & 0xFF];
    }
}

static uint32_t rol32(uint32_t x, unsigned n)
{
    n &= 31;
    return n ? (x << n) | (x >> (32 - n)) : x;
}

static uint32_t fnv1a(const char *s)
{
    uint32_t h = 0x811C9DC5u;
    for (; *s; s++) {
        h ^= (uint8_t)*s;
        h *= 0x01000193u;
    }
    return h;
}

static void password_esperada(const char *usuario, const unsigned char clave[8], char *salida, size_t n)
{
    uint32_t c = fnv1a(usuario);
    for (int i = 0; i < 8; i++)
        c = rol32((c ^ clave[i]) * 0x85EBCA6Bu, 13);
    snprintf(salida, n, "%08x%04x", c, (unsigned)(((c >> 16) ^ (c & 0xFFFFu) ^ 0x5A5Au) & 0xFFFFu));
}

static int entorno_sospechoso(void)
{
    CONTEXT ctx;
    LARGE_INTEGER f, a, b;
    volatile uint32_t x = 0;

    if (IsDebuggerPresent())
        return 1;

    memset(&ctx, 0, sizeof ctx);
    ctx.ContextFlags = CONTEXT_DEBUG_REGISTERS;
    if (GetThreadContext(GetCurrentThread(), &ctx) && (ctx.Dr0 || ctx.Dr1 || ctx.Dr2 || ctx.Dr3))
        return 1;

    QueryPerformanceFrequency(&f);
    QueryPerformanceCounter(&a);
    for (uint32_t i = 0; i < 100000; i++)
        x = rol32(x + i, 3) ^ 0x2468ACEu;
    QueryPerformanceCounter(&b);
    return ((double)(b.QuadPart - a.QuadPart) * 1000.0 / (double)f.QuadPart) > 300.0;
}

int main(void)
{
    unsigned char clave[8];
    char usuario[64], pw[64], esperada[32];

    if (entorno_sospechoso()) {
        puts("[!] Entorno sospechoso. Saliendo.");
        return 3;
    }

    memcpy(clave, CLAVE_CIFRADA, sizeof clave);
    rc4((const unsigned char *)"taller-rc4", 10, clave, sizeof clave);

    printf("Usuario (min 5): ");
    if (!fgets(usuario, sizeof usuario, stdin))
        return 1;
    usuario[strcspn(usuario, "\r\n")] = '\0';
    if (strlen(usuario) < 5) {
        puts("[-] Usuario demasiado corto.");
        return 1;
    }

    printf("Password: ");
    if (!fgets(pw, sizeof pw, stdin))
        return 1;
    pw[strcspn(pw, "\r\n")] = '\0';

    password_esperada(usuario, clave, esperada, sizeof esperada);
    if (strcmp(pw, esperada) == 0)
        puts("[+] Acceso concedido. Nivel 6 superado.");
    else
        puts("[-] Credenciales incorrectas.");
    return 0;
}
