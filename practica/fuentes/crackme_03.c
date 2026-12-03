/* crackme_03: secreto ofuscado con XOR + chequeo anti-debug simple.
 * Objetivo didáctico: ofuscación de strings, IsDebuggerPresent, análisis
 * estático vs dinámico. */
#include <stdio.h>
#include <string.h>
#include <windows.h>

static const unsigned char SECRET_ENC[] = {
    0x4E, 0x56, 0x1A, 0x54, 0x56, 0x44, 0x5E, 0x1A, 0x44, 0x58,
    0x44, 0x1A, 0x52, 0x4F, 0x47, 0x52, 0x45, 0x43, 0x58
};

int main(void)
{
    char secret[sizeof SECRET_ENC + 1];
    char buf[64];
    size_t i;

    if (IsDebuggerPresent()) {
        puts("[!] Depurador detectado. Saliendo.");
        return 2;
    }

    for (i = 0; i < sizeof SECRET_ENC; i++)
        secret[i] = (char)(SECRET_ENC[i] ^ 0x37);
    secret[sizeof SECRET_ENC] = '\0';

    printf("Password: ");
    if (!fgets(buf, sizeof buf, stdin))
        return 1;
    buf[strcspn(buf, "\r\n")] = '\0';

    if (strcmp(buf, secret) == 0)
        puts("[+] Correcto. Nivel 3 superado.");
    else
        puts("[-] Incorrecto.");
    return 0;
}
