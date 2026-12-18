# Embedded firmware on a microcontroller

For firmware that runs on a microcontroller, with or without an RTOS. Read it with a language file (C or C++), and [base.md](base.md) first for how to read the tables.

## Code structure

**Kinds of code** to place in the file: start-up and wiring; application logic; services (communication stacks, storage, state machines); drivers for one peripheral each; the board layer (pins, clocks, memory map); interrupt handlers; configuration; code shared between parts. Leave out the kinds the program does not have.

**Structures that suit this kind:**

- **Layers by distance from the hardware.** Application depends on services, services on drivers, drivers on the board layer and the vendor's hardware library. Nothing depends upward. Only drivers touch registers and the vendor library.
- **Flat modules.** A few modules, one per function or peripheral, and a `main` that wires them. For small firmware.
- **Layers with a port layer.** Like the first one, and the code that touches the hardware sits behind an interface that a host build replaces with a fake. For firmware whose logic is tested on a computer, or that runs on more than one board or chip.

**Execution model** is a separate choice and changes the rules below: a loop in `main` that handles flags set by interrupts; tasks under an RTOS; or run-to-completion state machines driven by events. Ask for it.

**Needs that justify more structure:**

- Layers: there is logic worth testing apart from the hardware, or more than one person works on it.
- A port layer: the logic is tested on a host, or the program runs on two or more boards or chips now or in an agreed plan.
- An RTOS: there are deadlines that a loop cannot meet, or several activities that wait on different events.
- Wrapping the vendor's hardware library: the port layer needs it, or the library is expected to change. Otherwise call it from the drivers directly.

## Language and build

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Build for the target | CI builds the firmware for the target with the language file's warnings as errors. | same, and the build is reproducible: the toolchain version is fixed | A local build | no |
| Configuration | Build options live in one configuration header or one file of the build system. `#ifdef` on a board or chip appears only in the board layer and the drivers. | same | same | no |
| Binary size | The flash and RAM sizes of each build are printed, and CI fails when a budget the file names is passed. | adds the budget with a margin | printed only | if unclear |

## Errors

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Driver calls | Every driver function returns a status, and its caller checks it. | same | same | no |
| Failure policy | The file says what the firmware does on a fault it cannot recover from (reset, safe state, or halt), in one place. | same, and each fault is counted and kept across a reset | same as `standard` | always |
| Watchdog | Enabled in release builds and fed from one place, which runs only when the main activities have made progress. | A windowed watchdog, and every task reports to it | enabled in release builds | if unclear |
| Waiting | Every wait on hardware has a timeout. No loop waits for a flag without one. | same | same | no |

## Memory, resources and concurrency

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Heap | Allocation only during start-up. After that, none. | None at all. Buffers are static or on the stack. | Allowed, and the file lists where | always |
| Stack | The stack size of each task and of the interrupt stack is set from a measurement (`-fstack-usage` or a runtime high-water mark), and the numbers are in the file. | adds a static analysis of the deepest call path | set by trial | if unclear |
| Interrupt handlers | Short. A handler clears the cause, captures data and signals a task or sets a flag. It does not block, allocate, or call a function that may. | same, and the longest run time of each handler is measured and written down | same as `standard` | no |
| Data shared with a handler | Declared `volatile` and also read and written through an atomic access or inside a critical section. `volatile` alone is not enough for data wider than one machine word. | same | same | no |
| RTOS use | Tasks and priorities are listed in the file. Tasks talk through queues or events. A mutex is never taken in a handler, and a mutex that tasks of different priority share has priority inheritance. | same | same | no |
| Register access | Through the vendor's register definitions or one header of the project, with named masks. No bare numbers. | same | same | no |
| Data on the wire | Read and written by explicit functions. No `struct` laid over a buffer, and the byte order is named. | same | A `struct` overlay with a static assert on its size | no |

## Security

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Data from communication | A length and a range check before any use, for every interface (UART, CAN, radio, USB, network). | same, and the parsers are fuzzed on a host | same as `standard` | no |
| Secrets | None in source. Keys live in protected storage that the chip provides. | same | none in source | no |
| Updates and debug | Firmware updates are signed and checked before use. The debug port is locked in release builds. | same | not required | always |

Ask about updates and debug only when the device is connected or leaves the control of its maker.

## Logging

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Log calls | One log macro with levels. It does not block, and it is not used in an interrupt handler except through a buffer that a task drains. Debug levels are compiled out of release builds. | same | `printf` allowed | no |

## Required tools

| Decision | standard | strict | light | Ask |
|---|---|---|---|---|
| Analysis | The language file's static analysis runs on the firmware sources in CI. | adds the vendor's or a certified analyzer | same as `standard` | if unclear |
| Size report | The size of the sections after each build (`size` of the toolchain, or the linker map). | same | same | no |
| Host tests | The logic that has no hardware dependence builds and runs on the host with the sanitizers of the language file. | same | not required | if unclear |

## Sources

Read for background, nothing copied: the Barr Group Embedded C Coding Standard; the JPL Institutional Coding Standard for the C Language; MISRA C and C++; Gerard Holzmann's "Power of Ten" rules; the vendor's own guides for the chip family in use.
