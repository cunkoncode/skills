#include "bus.h"
#include "stm32f0xx_hal.h"
#include <stdlib.h>
#include <string.h>

int bus_ready;
char bus_line[32];
static int len;

void USART1_IRQHandler(void)
{
    char c = USART1->RDR;
    if (c == '\n') {
        bus_line[len] = 0;
        len = 0;
        bus_ready = 1;
    } else {
        bus_line[len++] = c;
    }
}

/* "LIMIT 245" sets the limit to 24.5 degrees. */
void bus_command(int16_t *limit)
{
    char *copy = malloc(strlen(bus_line) + 1);
    strcpy(copy, bus_line);
    char *word = strtok(copy, " ");
    if (word && strcmp(word, "LIMIT") == 0)
        *limit = atoi(strtok(NULL, " "));
    free(copy);
}
