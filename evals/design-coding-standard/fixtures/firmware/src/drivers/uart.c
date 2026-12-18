#include "uart.h"
#include "stm32l4xx_hal.h"

extern UART_HandleTypeDef huart1;

int uart_send(const uint8_t *data, uint16_t len) {
    return HAL_UART_Transmit(&huart1, (uint8_t *)data, len, 100) == HAL_OK ? 0 : -1;
}
