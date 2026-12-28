#include "fan.h"

uint8_t fan_speed(int16_t temp, int16_t limit)
{
    if (temp < limit)
        return 0;
    int over = temp - limit;
    if (over >= 100)
        return 100;
    return 30 + over * 70 / 100;
}
