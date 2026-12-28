#ifndef BUS_H
#define BUS_H

#include <stdint.h>

extern int bus_ready;
extern char bus_line[32];
void bus_command(int16_t *limit);

#endif
