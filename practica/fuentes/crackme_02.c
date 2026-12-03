/* crackme_02: usuario + serial. Objetivo didáctico: reconocer un hash conocido,
 * leer el decompilador y escribir un keygen en Python. */
#include <stdio.h>
#include <string.h>

static unsigned int rol32(unsigned int x, unsigned int n)
{
    n &= 31;
    return (x << n) | (x >> (32 - n));
}

static unsigned int hash_user(const char *s)
{
    unsigned int h = 0x811C9DC5u;
    for (; *s; s++) {
        h ^= (unsigned char)*s;
        h *= 0x01000193u;
    }
    return h;
}

static unsigned int expected_serial(const char *user)
{
    return rol32(hash_user(user) ^ 0xA5A5A5A5u, 7);
}

int main(void)
{
    char user[64], line[64];
    unsigned int serial = 0;

    printf("Usuario (min 3): ");
    if (!fgets(user, sizeof user, stdin))
        return 1;
    user[strcspn(user, "\r\n")] = '\0';
    if (strlen(user) < 3) {
        puts("[-] Usuario demasiado corto.");
        return 1;
    }

    printf("Serial (8 hex): ");
    if (!fgets(line, sizeof line, stdin))
        return 1;
    if (sscanf(line, "%8x", &serial) == 1 && serial == expected_serial(user))
        puts("[+] Serial valido. Nivel 2 superado.");
    else
        puts("[-] Serial invalido.");
    return 0;
}
