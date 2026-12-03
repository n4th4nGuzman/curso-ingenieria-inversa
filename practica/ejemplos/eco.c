/* eco: programa de ejemplo (NO es un crackme) para practicar la terminal.
 * Lee un nombre, lo saluda y muestra cuantos bytes tiene y cual es el primero:
 * asi se ven los bytes invisibles (BOM, retorno de carro) que a veces llegan por la entrada. */
#include <stdio.h>
#include <string.h>

int main(void)
{
    char nombre[64];

    printf("Nombre: ");
    if (!fgets(nombre, sizeof nombre, stdin))
        return 1;
    nombre[strcspn(nombre, "\r\n")] = '\0';
    printf("Hola, %s! (%zu bytes; primer byte: 0x%02X)\n", nombre, strlen(nombre), (unsigned char)nombre[0]);
    return 0;
}
