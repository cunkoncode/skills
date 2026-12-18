# thermo-node

Firmware cho cảm biến nhiệt độ không dây, bán cho khách hàng lắp trong kho lạnh.

- Chip STM32L4, lập trình bằng C, không dùng RTOS.
- Đo nhiệt độ mỗi 10 giây, gửi qua UART tới module radio.
- Cập nhật firmware tại chỗ qua radio.
- Một lập trình viên làm chính, hai người review.
