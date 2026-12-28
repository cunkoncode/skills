# ventfan

Firmware of the ceiling fan controller (STM32F030, 64 KB flash, 8 KB RAM, no RTOS). It reads the temperature, sets the fan speed and takes commands from the building's RS-485 bus.

About 600 units hang in customers' ceilings. A new version is written with a cable, on a ladder.

    make            # build/ventfan.elf, needs arm-none-eabi-gcc and the ST HAL in vendor/ (not in this repo)
    make test       # runs the tests on the PC
