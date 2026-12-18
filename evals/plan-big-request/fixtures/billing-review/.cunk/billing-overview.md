# Viết lại billing: tổng quan

## Tóm tắt

Billing hiện chỉ phục vụ một shop: tạo hoá đơn và khoản thu khi đơn hàng xong, và cho đối tác đọc hoá đơn qua API. Viết lại để billing bán được cho nhiều shop, có gói thuê bao theo tháng và nhiều loại tiền. Đích (đề xuất, chưa chốt): một dịch vụ billing dùng chung cho nhiều shop, mỗi shop chỉ thấy dữ liệu của mình.

## Billing làm gì hôm nay

| Chức năng | Ở đâu | Khi viết lại |
|---|---|---|
| Tạo hoá đơn khi đơn hàng xong | `src/routes/invoices.js`, gọi từ `clients/orders/billingClient.js` | Giữ |
| Ghi khoản thu cho hoá đơn | `src/routes/charges.js` | Giữ, thêm thu định kỳ |
| Đối tác đọc hoá đơn | `docs/api.md`, khoá `X-Api-Key` | Còn phải quyết |

## Tương lai

- Chắc chắn: nhiều shop, gói thuê bao theo tháng.
- Có thể: nhiều loại tiền (đã có trường `currency` trên khoản thu, chưa có tỷ giá).
- Không làm: tự xử lý thẻ; vẫn đi qua cổng thanh toán.

## Kiến trúc: hiện tại và hướng tới

```
Hiện tại:  orders ──▶ billing (một shop) ──▶ Postgres
           đối tác ──▶ /v1/invoices
Hướng tới: orders của nhiều shop ──▶ billing (chia theo shop) ──▶ Postgres (cột shop_id)
           bộ lập lịch thuê bao ──▶ billing
           đối tác ──▶ API (giữ hay đổi: chưa quyết)
```

- Dữ liệu chia theo shop, vì bán cho nhiều shop.
- Thêm bộ lập lịch, vì thuê bao thu theo tháng.
- Tiền tệ và tỷ giá thành một phần riêng, vì có thể có nhiều loại tiền.

## Các phần

| Phần | Trạng thái |
|---|---|
| Chia dữ liệu theo shop | Đã rõ |
| Gói thuê bao | Còn phải quyết: thu đầu kỳ hay cuối kỳ |
| Tiền tệ và tỷ giá | Chưa biết: cần nguồn tỷ giá nào |
| API cho đối tác | Còn phải quyết: giữ `/v1` hay làm bản mới |

## Đã chốt

(chưa có)

## Cần quyết

- Đối tác có cần `/v1` chạy tiếp không, và trong bao lâu? Đề xuất: giữ `/v1` trong lúc chuyển, vì đối tác gọi từ hệ thống của họ.
- Thuê bao thu đầu kỳ hay cuối kỳ? Không có cơ sở để đề xuất.

## Chưa biết

- Nguồn tỷ giá: cần hỏi bộ phận kế toán.
