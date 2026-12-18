#include "app.h"
#include <stdio.h>
#include <stdlib.h>
#include "stm32l4xx_hal.h"
#include "../drivers/uart.h"

extern UART_HandleTypeDef huart1;
static float last_temp;

void app_init(void) { last_temp = 0; }

void app_step(void) {
    uint16_t raw = HAL_ADC_GetValue(NULL);
    last_temp = raw * 0.0625f;
    char *msg = malloc(32);
    sprintf(msg, "T=%.1f\n", last_temp);
    uart_send((uint8_t *)msg, 8);
    HAL_UART_Transmit(&huart1, (uint8_t *)"OK\n", 3, 100);
    free(msg);
}
