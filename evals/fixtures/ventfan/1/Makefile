CC = arm-none-eabi-gcc
CFLAGS = -mcpu=cortex-m0 -mthumb -Os -Wall -Ivendor/hal/Inc -Isrc
SRC = src/main.c src/fan.c src/temp.c src/bus.c

build/ventfan.elf: $(SRC)
	mkdir -p build
	$(CC) $(CFLAGS) $(SRC) vendor/hal/Src/*.c -Tvendor/STM32F030.ld -o $@

test:
	mkdir -p build
	cc -Wall -Isrc -o build/test_fan tests/test_fan.c src/fan.c
	./build/test_fan
