#include "bus.h"
#include "fan.h"
#include "stm32f0xx_hal.h"
#include "temp.h"

ADC_HandleTypeDef hadc;
TIM_HandleTypeDef htim3;

void fan_set(uint8_t percent)
{
    __HAL_TIM_SET_COMPARE(&htim3, TIM_CHANNEL_1, percent * 10);
}

int main(void)
{
    int16_t limit = 250;
    HAL_Init();
    HAL_ADC_Init(&hadc);
    HAL_TIM_PWM_Init(&htim3);
    HAL_TIM_PWM_Start(&htim3, TIM_CHANNEL_1);
    NVIC_EnableIRQ(USART1_IRQn);
    while (1) {
        if (bus_ready) {
            bus_command(&limit);
            bus_ready = 0;
        }
        fan_set(fan_speed(temp_read(), limit));
        HAL_Delay(500);
    }
}
