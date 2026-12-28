#include "temp.h"
#include "stm32f0xx_hal.h"

extern ADC_HandleTypeDef hadc;

int16_t temp_read(void)
{
    HAL_ADC_Start(&hadc);
    while (!(ADC1->ISR & 4))
        ;
    return (int16_t)((HAL_ADC_GetValue(&hadc) * 3300 / 4096 - 500));
}
