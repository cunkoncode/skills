#ifndef FAN_H
#define FAN_H

#include <stdint.h>

/* Speed in percent for a temperature in tenths of a degree. */
uint8_t fan_speed(int16_t temp, int16_t limit);
void fan_set(uint8_t percent);

#endif
