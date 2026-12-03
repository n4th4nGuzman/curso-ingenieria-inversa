/* crackme_05: serial de cuatro grupos de 16 bits con checksum.
 * Objetivo didáctico: mezcla de 16 bits (tipos ushort), semillas distintas por
 * grupo, un grupo final que es un checksum de los demás, y lectura con sscanf. */
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static uint16_t rol16(uint16_t x, unsigned n)
{
    n &= 15;
    return (uint16_t)((x << n) | (x >> ((16 - n) & 15)));
}

static uint16_t mezcla16(const char *s, uint16_t semilla)
{
    uint16_t acc = semilla;
    for (; *s; s++) {
        acc ^= (uint8_t)*s;
        acc = (uint16_t)(acc * 0x4F35u);
        acc = (uint16_t)(acc + 0x1337u);
        acc = rol16(acc, 5);
    }
    return acc;
}

static int serial_valido(const char *usuario, const uint16_t g[4])
{
    uint16_t a = mezcla16(usuario, 0xACE1);
    uint16_t b = mezcla16(usuario, 0x1D2C);
    uint16_t c = mezcla16(usuario, 0x9B3F);
    return g[0] == a && g[1] == b && g[2] == c && g[3] == (uint16_t)(a + b + c);
}

int main(void)
{
    char usuario[64], linea[64];
    unsigned int v[4];
    uint16_t g[4];

    printf("Usuario (min 3): ");
    if (!fgets(usuario, sizeof usuario, stdin))
        return 1;
    usuario[strcspn(usuario, "\r\n")] = '\0';
    if (strlen(usuario) < 3) {
        puts("[-] Usuario demasiado corto.");
        return 1;
    }

    printf("Serial (XXXX-XXXX-XXXX-XXXX): ");
    if (!fgets(linea, sizeof linea, stdin))
        return 1;
    if (sscanf(linea, "%4x-%4x-%4x-%4x", &v[0], &v[1], &v[2], &v[3]) == 4) {
        for (int i = 0; i < 4; i++)
            g[i] = (uint16_t)v[i];
        if (serial_valido(usuario, g)) {
            puts("[+] Serial valido. Nivel 5 superado.");
            return 0;
        }
    }
    puts("[-] Serial invalido.");
    return 0;
}
