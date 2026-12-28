#include "fan.h"
#include <assert.h>

int main(void)
{
    assert(fan_speed(240, 250) == 0);
    assert(fan_speed(250, 250) == 30);
    assert(fan_speed(400, 250) == 100);
    return 0;
}
