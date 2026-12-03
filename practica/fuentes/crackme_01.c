/* crackme_01: contraseña en texto plano. Objetivo didáctico: strings + comparación. */
#include <stdio.h>
#include <string.h>

int main(void)
{
    char buf[64];

    printf("Password: ");
    if (!fgets(buf, sizeof buf, stdin))
        return 1;
    buf[strcspn(buf, "\r\n")] = '\0';

    if (strcmp(buf, "mate-y-facturas") == 0)
        puts("[+] Correcto. Nivel 1 superado.");
    else
        puts("[-] Incorrecto.");
    return 0;
}
