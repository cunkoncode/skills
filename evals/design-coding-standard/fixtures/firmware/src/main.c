#include "app/app.h"
#include "board/board.h"

volatile int g_tick_flag;

void SysTick_Handler(void) { g_tick_flag = 1; }

int main(void) {
    board_init();
    app_init();
    for (;;) {
        if (g_tick_flag) {
            g_tick_flag = 0;
            app_step();
        }
    }
}
